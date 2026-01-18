from myprint import print
import sys

def main():
    if len(sys.argv) != 4:
        print("usage: python script.py <number1> " \
        "<operator> <number2>")
        print("example: python script.py 10 + 5")
        return

    try:
        num1 = float(sys.argv[1])
        operator = sys.argv[2]
        num2 = float(sys.argv[3])
        result = 0

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                raise ZeroDivisionError("division by " \
                "zero is not allowed")
                return
            result = num1 / num2
        else:
            print("error: invalid operator. " \
            "please use +, -, *, or /")
            return

        print(f"result: {result}")

    except ValueError:
        print("error: please provide valid numbers")
    except Exception as e:
        print(f"an unexpected error occurred: {e}")

if __name__ == "__main__":
    main()