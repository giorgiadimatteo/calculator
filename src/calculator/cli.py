from calculator.core import calculate


def main() -> None:
    memory = None
    print(
        "Start with an operator (e.g. +2) to reuse the last result. Press Ctrl+D or Ctrl+C to exit."
    )

    while True:
        try:
            expression = input("Insert operation: ")
            result = calculate(expression, memory)
            print(result)
            memory = result
        except EOFError, KeyboardInterrupt:
            break
        except ValueError as e:
            print(e)
        except ZeroDivisionError:
            print("Cannot divide by zero. Please try again.")


if __name__ == "__main__":
    main()
