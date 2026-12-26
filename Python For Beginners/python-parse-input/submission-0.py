from typing import List

def read_integers() -> List[int]:
    user_input = input()
    string_list = user_input.split(",")
    l = len(string_list)
    for i in range(l):
        string_list[i] = int(string_list[i])
        i += 1
    return string_list

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
