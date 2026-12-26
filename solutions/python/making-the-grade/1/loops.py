"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores: list[float]) -> list[int]:
    """Round all provided student scores."""
    for index, score in enumerate(student_scores):
        student_scores[index] = round(score)
    return student_scores


def count_failed_students(student_scores: list[int]) -> int:
    """Count the number of failing students out of the group provided."""
    count = 0
    for score in student_scores:
        if score <= 40:
            count += 1
        else:
            continue
    return count


def above_threshold(student_scores: list[int], threshold: int) -> list[int]:
    """Determine how many of the provided student scores were 'the best' based on the provided threshold."""
    best_scores = []
    for score in student_scores:
        if score >= threshold:
            best_scores.append(score)
    return best_scores


def letter_grades(highest: int) -> list[int]:
    """Create a list of grade thresholds based on the provided highest grade."""
    grade_range = (highest - 40) // 4
    return [41, 41 + grade_range, 41 + grade_range * 2, 41 + grade_range * 3]


def student_ranking(student_scores: list[float], student_names: list[str]) -> list[str]:
    """Organize the student's rank, name, and grade information in descending order."""
    for index, score in enumerate(student_scores):
        student_scores[index] = f'{index + 1}. {student_names[index]}: {score}'
    return student_scores


def perfect_score(student_info: list[list[str, int]]) -> list[str, int]:
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam."""
    perfect_list = []
    for name, grade in student_info:
        if grade == 100:
            perfect_list = [name, grade]
            break
        else:
            continue
    return perfect_list
