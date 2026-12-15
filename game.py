from questions import make_question

QUESTIONS_PER_ROUND = 10


def get_number(prompt):
    """Keeps asking until the player types a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please type a number.")


def stars_for_score(score):
    if score >= 9:
        return 3
    if score >= 7:
        return 2
    if score >= 5:
        return 1
    return 0


def play_level(level):
    """Plays one round. Returns the number of stars earned (0 to 3)."""
    print(f"\n=== {level['name']} ===")
    score = 0

    for i in range(1, QUESTIONS_PER_ROUND + 1):
        text, answer = make_question(level)
        guess = get_number(f"Question {i}: {text} = ")

        if guess == answer:
            print("Correct! Great job!")
            score += 1
        else:
            print(f"Not quite. {text} = {answer}. You'll get it next time!")

    stars = stars_for_score(score)
    print(f"\nYou got {score} out of {QUESTIONS_PER_ROUND}.")
    print("Stars: " + ("*" * stars if stars else "none yet, try again!"))
    return stars
