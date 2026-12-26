def divide_numbers(a: str, b: str) -> None:
    try:
        quotient = int(a) / int(b)
        print(quotient)
    except Exception as error:
        print("An error occurred:", error)
    return 0


# do not modify below this line
divide_numbers("10", "2")
divide_numbers("12", "0")
divide_numbers("2", "not a number")
