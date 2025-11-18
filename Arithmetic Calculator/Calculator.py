import time
# Import sys is technically not needed for just colors but is often included for console interaction
import sys 

# --- ANSI Color Codes for enhanced output ---
class Color:
    # Use standard colors that are usually well-supported
    GREEN = '\033[92m'  # For successful expression
    YELLOW = '\033[93m' # For the final result value
    RED = '\033[91m'    # For error messages
    BOLD = '\033[1m'
    END = '\033[0m'     # Reset color/formatting

# Loading animation
def loading():
    """Displays a simple loading animation."""
    a = '.'
    for i in range(5):
        a += '.'
        print(f'\rCalculating{a}', end='')
        time.sleep(0.1)
    print('\r Done ')

# Core Calculator Logic
def calculate_result(expression):
    """
    Evaluates the given arithmetic expression safely.
    :param expression: String containing the arithmetic expression.
    :return: The result of the calculation or an error message.
    """
    try:
        # 1. Clean the input: Remove spaces
        clean_expression = expression.replace(' ', '')
        
        # 2. Check for disallowed characters (safety)
        # Allows digits, decimal point, and standard operators (+, -, *, /, %) and parentheses
        if not all(c.isdigit() or c in '+-*/%.()' for c in clean_expression):
            # Prepend error message with a unique marker to identify it later
            return "ERROR: Invalid characters in expression."

        # 3. Use eval() for simple expression evaluation
        result = eval(clean_expression)
        
        # 4. Handle division by zero check for float results
        if isinstance(result, float) and (result == float('inf') or result == float('-inf')):
             return "ERROR: Division by zero."

        return result

    except ZeroDivisionError:
        return "ERROR: Division by zero."
    except Exception:
        return "ERROR: Invalid expression format."

# Main menu (Now the calculator loop)
def main_menu():
    """The main application loop for the calculator."""
    print("\n🧮 Welcome to the Python Command Line Calculator 🧮")
    print("Supported Operations: +, -, *, /, % (Modulo)")
    
    while True:
        print("\n================= Calculator System =================")
        
        # Display instructions for the user
        print("Enter an arithmetic expression (e.g., 5 * (10 + 2))")
        choice = input("or enter 'exit' to quit: ").strip().lower()

        if choice == 'exit':
            print("Thank you for using the calculator! 👋")
            loading()
            break
        
        if not choice:
            continue

        loading()
        
        # Calculate the result
        result = calculate_result(choice)
        
        # --- COLOR-CODED RESULT TAB ---
        print("\n--- RESULT ---")
        
        # Check if the result is an error (based on the unique 'ERROR:' marker)
        if isinstance(result, str) and result.startswith("ERROR:"):
            # Display the expression in standard color
            print(f"Expression: {choice}")
            # Display the error message in RED
            print(f"{Color.RED}{result}{Color.END}")
        else:
            # Display the expression in GREEN
            print(f"Expression: {Color.GREEN}{choice}{Color.END}")
            # Display the successful result in BOLD YELLOW
            print(f"Result: {Color.BOLD}{Color.YELLOW}{result}{Color.END}")
            
        print("--------------")
        # ------------------------------

# Run program
if __name__ == "__main__":
    main_menu()