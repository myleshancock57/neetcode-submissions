def divide_numbers(a: int, b: int) -> None:
    try:
        quotient = a/b
        print(quotient)
    except:
        print("An error occurred!")
    return 0



# do not modify below this line
divide_numbers(10, 2)
divide_numbers(12, 3)
divide_numbers(2, 0)
