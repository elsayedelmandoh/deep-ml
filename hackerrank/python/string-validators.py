"""String Validators
HackerRank - python track
"""

def is_alnum(string):
    for i in range(len(string)):
        if string[i].isalnum():
            return True
    return False

def is_alpha(string):
    for i in range(len(string)):
        if string[i].isalpha():
            return True
    return False

def is_digit(string):
    for i in range(len(string)):
        if string[i].isdigit():
            return True
    return False

def is_lower(string):
    for i in range(len(string)):
        if string[i].islower():
            return True
    return False

def is_upper(string):
    for i in range(len(string)):
        if string[i].isupper():
            return True
    return False


if __name__ == '__main__':
    s = input()
    print(is_alnum(s))
    print(is_alpha(s))
    print(is_digit(s))
    print(is_lower(s))
    print(is_upper(s))
