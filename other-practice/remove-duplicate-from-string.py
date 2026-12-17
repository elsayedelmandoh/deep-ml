"""Remove Duplicate from String
Practice problem

Another way

Another way

Another way
"""


'''
take a string as input
split the string as list
filter the list to remove duplicate
return the list as string after joining the list
'''


def removeDuplicate(string):
    words = list(string.split()) # ['hello', 'hello', 'rio', 'rio']
    for word in words:
        if word in words:
            words.remove(word)
    return " ".join(words)

print(removeDuplicate("hello hello rio rio "))


def remove_duplicate_words_from(sentence):
  words_list = sentence.split(" ")
  result = []
  for word in words_list:
    if word not in result:
      result.append(word)
  return " ".join(result)

# Testing Ouput
print(remove_duplicate_words_from("Hello Elzero Web Web Hello School"))


def remove_duplicate_words_from(sentence):
  words_list = sentence.split(" ")
  unique_only = list(dict.fromkeys(words_list)) # not duplicate words
  final_result = " ".join(unique_only)
  return final_result

# Testing Ouput
print(remove_duplicate_words_from("Hello Elzero Web Web Hello School"))
# Hello Elzero Web School


def remove_duplicate_words_from(sentence):
  return " ".join(list(dict.fromkeys(sentence.split(" "))))

# Testing Ouput
print(remove_duplicate_words_from("Hello Elzero Web Web Hello School"))
# Hello Elzero Web School
