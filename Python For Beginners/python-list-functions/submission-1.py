from typing import List # this is used to add type hints for List type

def get_sum(nums: List[int]) -> int:
    _sum = 0
    for num in nums:
        _sum = _sum + num
    return _sum

def get_min(nums: List[int]) -> int:
    _min = float('inf')
    for num in nums:
        if num < _min:
            _min = num
    return _min

def get_max(nums: List[int]) -> int:
    _max = float('-inf')
    for num in nums:
        if num > _max:
            _max = num
    return _max

# do not modify below this line
print(get_sum([1, 2, 3, 4, 5]))
print(get_sum([5, 4, 5, 6]))

print(get_min([7, 3, 4, 5]))
print(get_min([5, 4, 5, 6]))

print(get_max([7, 3, 4, 5]))
print(get_max([5, 4, 5, 6]))
