def calculate_average(marks):
    return sum(marks) / len(marks)


def get_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"


def print_result(name, marks):
    total = sum(marks)
    average = calculate_average(marks)
    grade = get_grade(average)

    print("Name:", name)
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)


# Test cases
assert get_grade(80) == "A"
assert get_grade(70) == "B"
assert get_grade(60) == "C"
assert get_grade(59) == "F"

print_result("Ali", [80, 70, 90])
print("All tests passed!")