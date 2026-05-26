def calculate_highest_marks_in_maths(student_marks):
    highest_marks_in_maths=0
    highest_marks_in_maths_name=""
    for student in student_marks:
        if student.get("maths")>highest_marks_in_maths:
            highest_marks_in_maths=student.get("maths")
            highest_marks_in_maths_name=student.get("name")
    print(f"The highest marks in maths{highest_marks_in_maths} by {highest_marks_in_maths_name}")
def calculate_highest_marks_in_science(student_marks):
    highest_marks_in_science=0
    highest_marks_in_science_name=""
    for student in student_marks:
        if student.get("science")>highest_marks_in_science:
            highest_marks_in_science=student.get("science")
            highest_marks_in_science_name=student.get("name")
    print(f"The highest marks in science{highest_marks_in_science} by {highest_marks_in_science_name}")
student_1 = {
    "name":"alice",
    "science":90,
    "maths":67,
    "english":56
}
student_2 = {
    "name":"bob",
    "science":100,
    "maths":87,
    "english":98
}
student_3 = {
    "name":"john",
    "science":89,
    "maths":70,
    "english":76
}
student_marks=[student_1,student_2,student_3]
calculate_highest_marks_in_maths(student_marks)
calculate_highest_marks_in_science(student_marks)