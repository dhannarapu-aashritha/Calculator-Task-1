import math
import sys

# Color Constants for Terminal Interface (ANSI escape codes)
CLR_HEADER = "\033[95m"  # Purple
CLR_BLUE = "\033[94m"    # Blue
CLR_CYAN = "\033[96m"    # Cyan
CLR_GREEN = "\033[92m"   # Green
CLR_YELLOW = "\033[93m"  # Yellow
CLR_RED = "\033[91m"     # Red
CLR_BOLD = "\033[1m"     # Bold
CLR_RESET = "\033[0m"    # Reset

# Session History
history = []

def add(a, b):
    """Returns the sum of a and b."""
    return a + b

def subtract(a, b):
    """Returns the difference of a and b."""
    return a - b

def multiply(a, b):
    """Returns the product of a and b."""
    return a * b

def divide(a, b):
    """Returns the quotient of a and b. Handles division by zero."""
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b

def power(a, b):
    """Returns a raised to the power of b."""
    return math.pow(a, b)

def modulo(a, b):
    """Returns the remainder of division of a by b."""
    if b == 0:
        raise ValueError("Modulo by zero is not allowed.")
    return a % b

def square_root(a):
    """Returns the square root of a. Handles negative inputs."""
    if a < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return math.sqrt(a)

def print_header():
    """Prints a beautiful banner for the calculator."""
    print(f"\n{CLR_HEADER}{CLR_BOLD}" + "="*50)
    print("        🚀 PREMIUM COMMAND-LINE CALCULATOR 🚀")
    print("="*50 + f"{CLR_RESET}")

def print_menu():
    """Displays the menu options available to the user."""
    print(f"\n{CLR_BLUE}{CLR_BOLD}Select an operation:{CLR_RESET}")
    print(f"  {CLR_CYAN}1.{CLR_RESET} Add (+)")
    print(f"  {CLR_CYAN}2.{CLR_RESET} Subtract (-)")
    print(f"  {CLR_CYAN}3.{CLR_RESET} Multiply (*)")
    print(f"  {CLR_CYAN}4.{CLR_RESET} Divide (/)")
    print(f"  {CLR_CYAN}5.{CLR_RESET} Power (^)")
    print(f"  {CLR_CYAN}6.{CLR_RESET} Modulo (%)")
    print(f"  {CLR_CYAN}7.{CLR_RESET} Square Root (√)")
    print(f"  {CLR_CYAN}8.{CLR_RESET} View History")
    print(f"  {CLR_CYAN}9.{CLR_RESET} Exit")
    print(f"{CLR_BLUE}" + "-"*50 + f"{CLR_RESET}")

def get_number_input(prompt):
    """Safely gets a numerical input from the user."""
    while True:
        try:
            val = input(prompt).strip()
            # Support exit command directly inside prompts
            if val.lower() == 'exit':
                return 'exit'
            return float(val)
        except ValueError:
            print(f"{CLR_RED}❌ Invalid input. Please enter a valid number (or type 'exit').{CLR_RESET}")

def show_history():
    """Prints the history of operations performed during the session."""
    print(f"\n{CLR_YELLOW}{CLR_BOLD}📜 CALCULATION HISTORY:{CLR_RESET}")
    if not history:
        print(f"  {CLR_YELLOW}No operations performed yet in this session.{CLR_RESET}")
    else:
        for idx, entry in enumerate(history, start=1):
            print(f"  {CLR_GREEN}{idx}. {entry}{CLR_RESET}")
    print(f"{CLR_YELLOW}" + "-"*50 + f"{CLR_RESET}")

def main():
    """Main execution loop for the calculator."""
    # Enable virtual terminal processing on Windows for ANSI colors to work correctly
    if sys.platform == 'win32':
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
        except Exception:
            pass

    print_header()
    
    while True:
        print_menu()
        choice = input(f"{CLR_BOLD}Enter choice (1-9): {CLR_RESET}").strip()
        
        if choice == '9' or choice.lower() == 'exit':
            print(f"\n{CLR_GREEN}{CLR_BOLD}Thank you for using Premium Calculator! Goodbye! 👋{CLR_RESET}\n")
            break
            
        if choice == '8':
            show_history()
            continue
            
        if choice not in ['1', '2', '3', '4', '5', '6', '7']:
            print(f"{CLR_RED}❌ Invalid choice! Please enter a number between 1 and 9.{CLR_RESET}")
            continue

        # Square root operation only requires 1 input
        if choice == '7':
            print(f"\n{CLR_CYAN}--- Square Root Operation ---{CLR_RESET}")
            num = get_number_input(f"Enter number: ")
            if num == 'exit':
                print(f"\n{CLR_GREEN}{CLR_BOLD}Thank you for using Premium Calculator! Goodbye! 👋{CLR_RESET}\n")
                break
                
            try:
                result = square_root(num)
                # Format to remove unnecessary trailing decimals if it's a whole number
                formatted_num = int(num) if num.is_integer() else num
                formatted_res = int(result) if result.is_integer() else f"{result:.4f}"
                
                record = f"√({formatted_num}) = {formatted_res}"
                history.append(record)
                
                print(f"\n{CLR_GREEN}{CLR_BOLD}🎯 Result: √({formatted_num}) = {CLR_YELLOW}{formatted_res}{CLR_RESET}")
            except ValueError as e:
                print(f"\n{CLR_RED}❌ Error: {e}{CLR_RESET}")
                
        else:
            op_names = {
                '1': ('Addition', '+'),
                '2': ('Subtraction', '-'),
                '3': ('Multiplication', '*'),
                '4': ('Division', '/'),
                '5': ('Power', '^'),
                '6': ('Modulo', '%')
            }
            op_name, symbol = op_names[choice]
            
            print(f"\n{CLR_CYAN}--- {op_name} Operation ---{CLR_RESET}")
            num1 = get_number_input("Enter first number: ")
            if num1 == 'exit':
                print(f"\n{CLR_GREEN}{CLR_BOLD}Thank you for using Premium Calculator! Goodbye! 👋{CLR_RESET}\n")
                break
                
            num2 = get_number_input("Enter second number: ")
            if num2 == 'exit':
                print(f"\n{CLR_GREEN}{CLR_BOLD}Thank you for using Premium Calculator! Goodbye! 👋{CLR_RESET}\n")
                break

            try:
                if choice == '1':
                    result = add(num1, num2)
                elif choice == '2':
                    result = subtract(num1, num2)
                elif choice == '3':
                    result = multiply(num1, num2)
                elif choice == '4':
                    result = divide(num1, num2)
                elif choice == '5':
                    result = power(num1, num2)
                elif choice == '6':
                    result = modulo(num1, num2)
                
                # Prettify numbers (convert floats to ints if they are whole numbers)
                formatted_n1 = int(num1) if num1.is_integer() else num1
                formatted_n2 = int(num2) if num2.is_integer() else num2
                formatted_res = int(result) if isinstance(result, (int, float)) and result.is_integer() else (f"{result:.4f}" if isinstance(result, float) else result)

                record = f"{formatted_n1} {symbol} {formatted_n2} = {formatted_res}"
                history.append(record)
                
                print(f"\n{CLR_GREEN}{CLR_BOLD}🎯 Result: {formatted_n1} {symbol} {formatted_n2} = {CLR_YELLOW}{formatted_res}{CLR_RESET}")
            except (ValueError, ZeroDivisionError) as e:
                print(f"\n{CLR_RED}❌ Error: {e}{CLR_RESET}")

if __name__ == '__main__':
    main()
