"""Alphabet Rangoli
HackerRank - python track
"""

def print_rangoli(size):
    # your code goes here
    import string
    strlow = string.ascii_lowercase

    # # top and middle
    for i in reversed(strlow[0:size]): # 0 1 2 3 4 = e d c b a
        print('-'.join(strlow[size - 1:ord(i) - 97:-1] + strlow[ord(i) - 97:size]).center(4 * size - 3, '-'))


    # # bottom
    for i in strlow[1:size]: # 1 2 3 4 = b c d e
        print('-'.join(strlow[size - 1:ord(i) - 97:-1] + strlow[ord(i) - 97:size]).center(4 * size - 3, '-'))
