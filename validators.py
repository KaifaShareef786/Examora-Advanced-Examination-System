import re


def validate_student(student_id, name):

    if not student_id.strip():
        return "Student ID is required."

    if not name.strip():
        return "Student name is required."

    if len(student_id) > 30:
        return "Student ID is too long."

    if len(name) < 2:
        return "Name must contain at least two characters."

    return None


def validate_marks(obtained, total):

    if total <= 0:
        return "Total marks must be greater than zero."

    if obtained < 0:
        return "Obtained marks cannot be negative."

    if obtained > total:
        return "Obtained marks cannot exceed total marks."

    return None


def validate_email(email):

    if not email:
        return None

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    if not re.match(pattern, email):
        return "Please enter a valid email address."

    return None


def validate_exam(exam_name, subject):

    if not exam_name.strip():
        return "Examination name is required."

    if not subject.strip():
        return "Subject name is required."

    return None
