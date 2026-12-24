# Write that prompts the user to input student marks. The input should be between 0 and 100.Then output the correct grade: 
# A > 79 , B - 60 to 79, C  > 49 to 59, D - 40 to 49, E - less 40


marks = range(0, 101)
grades = ['A', 'B', 'C', 'D', 'E']

def check_grade(mark: int) -> str:
    if mark not in marks:
        return "Invalid mark: please enter a value between 0 and 100."
    if mark > 79:
        return grades[0]
    elif mark >= 60:
        return grades[1]
    elif mark >= 49:
        return grades[2]
    elif mark >= 40:
        return grades[3]
    else:
        return grades[4]

grader = check_grade(int(input("Please enter the student's mark: ")))
print(grader)
    