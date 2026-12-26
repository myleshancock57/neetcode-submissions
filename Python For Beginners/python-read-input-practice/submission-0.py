def add_two_numbers() -> int:
    user_input = input()
    user_list = user_input.split(",")
    sum = 0
    for i in range(len(user_list)):
        sum += int(user_list[i])
        i += 1
    return sum





# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
