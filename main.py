from levels import LEVELS
from game import play_level
from progress import load_progress, save_stars


def show_menu(progress):
    print("\n=== MATH LEARNING GAME ===")
    for level_id, level in LEVELS.items():
        best = progress.get(str(level_id), 0)
        print(f"{level_id}. {level['name']}   best: {'*' * best or '-'}")
    print("q. Quit")


def main():
    progress = load_progress()

    while True:
        show_menu(progress)
        choice = input("Pick a level: ").strip().lower()

        if choice == "q":
            print("Bye! Keep practicing!")
            break

        if choice.isdigit() and int(choice) in LEVELS:
            level_id = int(choice)
            stars = play_level(LEVELS[level_id])
            save_stars(progress, level_id, stars)
        else:
            print("Please pick a level number or q.")


main()
