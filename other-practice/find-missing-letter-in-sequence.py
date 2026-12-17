"""Find Missing Letter in Sequence
Practice problem

sudo code

another way
"""


'''
import string to retrun => 'abcdefghijklmnopqrstuvwxyz'
def findMissingLetter(list):
    loop zip(string.ascii_lowercase, list)
    if string.ascii_lowercase[i] != list[i]:
        return string.ascii_lowercase[i]
'''


import string


def findMissingLetter(list):
    for i in range(len(list)):
        if string.ascii_lowercase[i] != list[i]:
            return string.ascii_lowercase[i]
    return "No Missing Letter In List"
    
list = 'abcdf'
print(findMissingLetter(list))


def find_missing_letter_in(givenLetters):
  alpha = string.ascii_lowercase
  start = alpha.index(givenLetters[0])
  for letter in alpha[start:]:
    if letter not in givenLetters:
      return letter

  return f"No Missing Letter In Sequence"

print(find_missing_letter_in("abcdeghi"))  # f


print(find_missing_letter_in("defgi"))  # h


print(find_missing_letter_in("xyz"))  # No Missing Letter In Sequence
