"""Remove a Character from a String
Practice problem

another way

another way
"""


'''
take char and string as input
looop through the string
if i == char lower or upper
remove it from the string
return the string
'''


def removeCharFrom(string,char):
    for c in string:
        if c == char.lower() or c == char.upper():
            string = string.replace(c,"")
    return string

print(removeCharFrom("kHellkkKKKKkkko wokKkrldkk ",'k'))


print(removeCharFrom("FHellffFFFFFo woFFFFFrldFFF ",'f'))


print(removeCharFrom("Hell@@@@@@@@@o wo@@@@rld@@@ ",'@'))


def remove_char_from(word, c):
  word_without_char = []
  for char in word:
    if char != c.lower() and char != c.upper():
      word_without_char.append(char) 
  return "".join(word_without_char)


def remove_char_from(word, c):
    return ''.join(filter(lambda x: x != c.upper() and x != c.lower() , word))

# Testing Ouput
print(remove_char_from("ElddzeroD WebDD ddSchool", "d"))  # Elzero Web School


print(remove_char_from("ElxzeroX Web Sxchool", "x"))  # Elzero Web School


print(remove_char_from("Elzero@ Web@@ @@School", "@"))  # Elzero Web School
