"""Add Commas and Underscore to a Number
Practice problem

Another way
"""


'''
if 3 digit number , not need to add comma and underscore
if 6 digit number, put underscore after 3 digit number
if 9 digit number, put comma after 3 digit number and underscore after 6 digit number

steps:
take a number as input
convert it to string into list
count qual last 3 digits to insert underscore
through loop from count - 3 digits to beginning number
insert comma after 3 digit number
'''


def addCommasAndUnderscore(num):
    if len(str(num)) > 3:
        ls = list(str(num))
        count = len(ls) - 3 # 4
        ls.insert(count,'_')
        if count > 3 :
            for _ in ls[count-3::-3]:
                count -= 3
                if count != 0:
                    ls.insert(count,',')
                    
            return ''.join(ls)
        return ''.join(ls)
    return num

print(addCommasAndUnderscore(15))
print(addCommasAndUnderscore(155))
print(addCommasAndUnderscore(15555))
print(addCommasAndUnderscore(1254345567556489))


def addCommasAndUnderscore(num):
    formatted = f'{num:,}'
    if len(formatted) > 3:
        to_list = formatted.split(',')
        first_part = to_list[:-1]
        first_join= int(''.join(first_part))
        first_format = f'{first_join:,}'
        res = f'{first_format}_{to_list[-1]}'
        return res
    return formatted

print(addCommasAndUnderscore(15))
print(addCommasAndUnderscore(155))
print(addCommasAndUnderscore(15555))
print(addCommasAndUnderscore(1254345567556489))
