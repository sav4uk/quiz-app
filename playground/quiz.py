def calculate_score(correct: int, total: int) -> float:
    if total == 0:
        raise ValueError("A quiz must have at least one question")
    return round(correct/ total * 100, 1)


print(calculate_score(2, 3))
print(calculate_score(9,10))
print(calculate_score(0,0))