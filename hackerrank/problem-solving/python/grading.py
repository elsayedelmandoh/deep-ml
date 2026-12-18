def gradingStudents(grades):
    result = []
    for grade in grades:
        if grade >= 38:
            rounded = ((grade // 5) + 1) * 5
            if rounded - grade < 3:
                grade = rounded
        result.append(grade)
    return result
