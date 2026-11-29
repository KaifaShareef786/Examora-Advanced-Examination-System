def percentage(obtained, total):

    if total <= 0:
        return 0

    return (obtained / total) * 100


def grade(percent):

    if percent >= 90:
        return "A+"

    elif percent >= 80:
        return "A"

    elif percent >= 70:
        return "B"

    elif percent >= 60:
        return "C"

    elif percent >= 50:
        return "D"

    else:
        return "F"


def result_status(percent, passing_percent=50):

    if percent >= passing_percent:
        return "Pass"

    return "Needs Review"


def calculate_gpa(percent):

    if percent >= 90:
        return 4.0

    elif percent >= 85:
        return 3.7

    elif percent >= 80:
        return 3.3

    elif percent >= 75:
        return 3.0

    elif percent >= 70:
        return 2.7

    elif percent >= 65:
        return 2.3

    elif percent >= 60:
        return 2.0

    elif percent >= 50:
        return 1.0

    return 0.0


def performance_category(percent):

    if percent >= 85:
        return "Excellent"

    elif percent >= 70:
        return "Good"

    elif percent >= 50:
        return "Average"

    return "Needs Improvement"


def calculate_average(values):

    if not values:
        return 0

    return sum(values) / len(values)


def calculate_total(obtained_marks, maximum_marks):

    obtained = sum(obtained_marks)
    maximum = sum(maximum_marks)

    percent = percentage(obtained, maximum)

    return {
        "obtained": obtained,
        "maximum": maximum,
        "percentage": round(percent, 2),
        "grade": grade(percent),
        "status": result_status(percent)
    }
