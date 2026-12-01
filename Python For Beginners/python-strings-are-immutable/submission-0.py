def remove_fourth_character(word: str) -> str:
    before_fourth_char = word[:3]
    after_fourth_char = word[4:]
    s = before_fourth_char + after_fourth_char
    return s


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
