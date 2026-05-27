def calculate_grade(score: int):
    if score >= 90:
        return "A"
    elif score < 90 and score >= 75:
        return "B"
    elif score < 75 and score >= 60:
        return "C"
    elif score < 60 and score >= 40:
        return "D"
    else:
        return "F"
        
        
def generate_student_report(name: str, score: int):
    grade = calculate_grade(score)
    return print(f"{name} has scored {score} and recived grade {grade}")

generate_student_report("shubham", 96)
generate_student_report("versa", 89)
generate_student_report("aman", 80)
generate_student_report("neha", 45)
generate_student_report("priya", 69)
generate_student_report("ayshi", 30)
generate_student_report("raj", 60)
generate_student_report("riya", 70)
generate_student_report("sujay", 100)