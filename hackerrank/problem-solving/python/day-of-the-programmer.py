import os


def dayOfProgrammer(year):
    if year == 1918:
        return "26.09.1918"
    if year < 1918:
        leap = year % 4 == 0
    else:
        leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
    day = 12 if leap else 13
    return f"{day}.09.{year}"


if __name__ == "__main__":
    year = int(input().strip())
    result = dayOfProgrammer(year)
    with open(os.environ["OUTPUT_PATH"], "w") as fptr:
        fptr.write(result + "\n")
