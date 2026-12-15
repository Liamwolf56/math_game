import random


def make_question(level):
    """Returns (question_text, correct_answer) for the given level."""
    op = random.choice(level["ops"])
    top = level["max_number"]
    times_max = level["times_max"]

    if op == "+":
        a = random.randint(0, top)
        b = random.randint(0, top)
        answer = a + b
    elif op == "-":
        a = random.randint(0, top)
        b = random.randint(0, top)
        if b > a:
            a, b = b, a  # no negative answers for kids
        answer = a - b
    elif op == "*":
        a = random.randint(1, times_max)
        b = random.randint(1, times_max)
        answer = a * b
    else:  # division with whole-number answers
        b = random.randint(1, times_max)
        answer = random.randint(1, times_max)
        a = b * answer

    symbol = "x" if op == "*" else op
    return f"{a} {symbol} {b}", answer
