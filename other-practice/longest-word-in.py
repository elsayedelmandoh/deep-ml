"""Longest Word in
Practice problem

another way

another way
"""


'''
take a string as input
split the string 
loop through the string
set longest word is first word
check if current word is longer than first word
set longest word to current word
'''


def longestWord(string):
    ls = list(string.split())
    longest = ls[0]
    for word in ls:
        if len(word) > len(longest):
            longest = word
    return longest

print(longestWord("The quick brown fox jumps over the lazzzzzzzzzzy dog"))


def longest_word_in(sentence):
  count = 0
  words_list = sentence.split(" ")
  for word in words_list:
    if len(word) > count:
      count = len(word)
      longest = word
  return longest


def longest_word_in(sentence):
  longest = ""
  words_list = sentence.split(" ")
  for word in words_list:
    if len(word) > len(longest):
      longest = word
  return longest

# Testing Ouput
print(longest_word_in("In Programming We Love Elzero Academy Tooooooooooo Much")) # Tooooooooooo
