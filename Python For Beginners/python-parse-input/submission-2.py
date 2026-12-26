from typing import List

def read_integers() -> List[int]:
    user_input = input()
    user_list = user_input.split(",")
    for i in range(len(user_list)):
        user_list[i] = int(user_list[i])
        i += 1
    return user_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
