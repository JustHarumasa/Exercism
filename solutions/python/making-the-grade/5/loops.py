"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores: list[float]) -> list[int]:
    """Round all provided student scores."""
    return [round(score) for score in student_scores]


def count_failed_students(student_scores: list[int]) -> int:
    """Count the number of failing students out of the group provided."""
    return sum(1 for score in student_scores if score <= 40)


def above_threshold(student_scores: list[int], threshold: int) -> list[int]:
    """Determine how many of the provided student scores were 'the best' based on the provided threshold."""
    return [score for score in student_scores if score >= threshold]


def letter_grades(highest: int) -> list[int]:
    """Create a list of grade thresholds based on the provided highest grade."""
    return [41 + (highest - 40) // 4 * times for times in range(0, 4)]


def student_ranking(student_scores: list[float], student_names: list[str]) -> list[str]:
    """Organize the student's rank, name, and grade information in descending order."""
    for index, score in enumerate(student_scores):
        student_scores[index] = f'{index + 1}. {student_names[index]}: {score}'
    return student_scores


def perfect_score(student_info: list[list[str, int]]) -> list[str, int]:
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam."""
    for student in student_info:
        if student[1] == 100:
            return student
    return []
