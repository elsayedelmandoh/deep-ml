"""Summation of Numbers
Practice problem

sudo code
"""


'''
> take numbers
> create sum = 0
> loop through numbers
> add summuation number and sum
> print sum
'''


inp = input("Enter numbers between space: ")
sum = 0 
for i in inp.split():
    sum += int(i)
print(sum)
