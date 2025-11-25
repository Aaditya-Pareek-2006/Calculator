# Phone-style Calculator in Python (Console)

def print_screen(display):
    """Show the calculator screen with current display value."""
    print("\n" + "=" * 34)
    print("           PHONE CALCULATOR")
    print("=" * 34)
    print(f"\n        ┌───────────────┐")
    print(f"        │ {display:<13} │")
    print("        └───────────────┘\n")


def print_keypad():
    """Show the phone-style keypad layout."""
    print("    ┌───────┬───────┬───────┬───────┐")
    print("    │   7   │   8   │   9   │   /   │")
    print("    ├───────┼───────┼───────┼───────┤")
    print("    │   4   │   5   │   6   │   *   │")
    print("    ├───────┼───────┼───────┼───────┤")
    print("    │   1   │   2   │   3   │   -   │")
    print("    ├───────┼───────┼───────┼───────┤")
    print("    │   0   │   .   │   %   │   +   │")
    print("    └───────┴───────┴───────┴───────┘")
    print("\n   AC = Clear all,  DEL = Backspace")
    print("   =  = Evaluate,   q   = Quit\n")


def apply_operator(a, b, op):
    """Apply arithmetic operation to two numbers."""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    else:
        return b  # Fallback


def format_display(value):
    """Format value for display (int if whole, else float)."""
    if isinstance(value, str):
        return value
    if value == int(value):
        return str(int(value))
    return str(value)


def calculator():
    display = "0"            # what user sees
    first_operand = None     # stored number
    pending_op = None        # +, -, *, /
    reset_next = False       # if True, next digit starts new number

    while True:
        print_screen(display)
        print_keypad()

        key = input("👉 Press a key (0-9, +, -, *, /, ., %, =, AC, DEL, q): ").strip().lower()

        # Quit
        if key == "q":
            print("\nGoodbye! 👋")
            break

        # Clear all
        if key == "ac":
            display = "0"
            first_operand = None
            pending_op = None
            reset_next = False
            continue

        # Delete last digit
        if key == "del":
            if reset_next:
                continue
            if len(display) > 1:
                display = display[:-1]
            else:
                display = "0"
            continue

        # If key is digit
        if key in [str(i) for i in range(10)]:
            if reset_next or display == "0":
                display = key
                reset_next = False
            else:
                display += key
            continue

        # Decimal point
        if key == ".":
            if reset_next:
                display = "0."
                reset_next = False
            elif "." not in display:
                display += "."
            continue

        # Percentage: current / 100
        if key == "%":
            try:
                value = float(display)
                value = value / 100
                display = format_display(value)
                reset_next = True
            except ValueError:
                display = "Error"
                reset_next = True
            continue

        # Operator keys
        if key in {"+", "-", "*", "/"}:
            try:
                current = float(display)
            except ValueError:
                display = "Error"
                reset_next = True
                continue

            if first_operand is None:
                first_operand = current
            elif pending_op is not None and not reset_next:
                try:
                    first_operand = apply_operator(first_operand, current, pending_op)
                except ZeroDivisionError as e:
                    display = "Error"
                    first_operand = None
                    pending_op = None
                    reset_next = True
                    continue

            pending_op = key
            display = format_display(first_operand)
            reset_next = True
            continue

        # Equals: evaluate
        if key == "=":
            if pending_op is None or first_operand is None:
                continue
            try:
                current = float(display)
                result = apply_operator(first_operand, current, pending_op)
                display = format_display(result)
                first_operand = result
                pending_op = None
                reset_next = True
            except ZeroDivisionError:
                display = "Error"
                first_operand = None
                pending_op = None
                reset_next = True
            continue

        # Invalid key
        print("❌ Invalid key. Try again.")

# Run the calculator
if __name__ == "__main__":
    calculator()
