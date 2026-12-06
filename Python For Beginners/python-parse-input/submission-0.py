from typing import List

def read_integers() -> List[int]:
    lst = input().split(",")
    return [int(x) for x in lst]

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
