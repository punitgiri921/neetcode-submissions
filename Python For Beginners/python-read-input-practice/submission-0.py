def add_two_numbers() -> int:
    nums = input().strip()
    num_lst = nums.split(",")
    sum_ = 0
    for x in num_lst:
        num = int(x)
        sum_ = num + sum_
    return sum_




# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
