import random

GAME_NAME = "RNG Bonanza"
DIFFICULTY_NAMES = ("Easy", "Normal", "Hard")
DIFFICULTIES = {
    "1": {"name": "Easy", "maximum": 20, "attempts": 7},
    "2": {"name": "Normal", "maximum": 50, "attempts": 6},
    "3": {"name": "Hard", "maximum": 100, "attempts": 6},
}
ACHIEVEMENT_NAMES = [
    "Lucky Guess",
    "Still lucky?",
    "Overflowing Luck",
]

class Player:
    def __init__(self, name):
        self.name = name
        self.games = 0
        self.wins = 0
        self.losses = 0
        self.points = 0
        self.best_score = 0
        self.achievements = []
        self.history = []
        self.current_streak = 0
        self.best_streak = 0
    def add_win(self, score, difficulty):
        self.games += 1
        self.wins += 1
        self.current_streak += 1
        if self.current_streak > self.best_streak:
            self.best_streak = self.current_streak
        self.points += score
        if score > self.best_score:
            self.best_score = score
        if "Lucky Guess" not in self.achievements:
            self.achievements.append("Lucky Guess")
        if self.wins >= 3:
            if "Still lucky?" not in self.achievements:
                self.achievements.append("Still lucky?")
        if difficulty == "Hard":
            if "Overflowing Luck" not in self.achievements:
                self.achievements.append("Overflowing Luck")
    def add_loss(self):
        self.games += 1
        self.losses += 1
        self.current_streak = 0
    def win_rate(self):
        if self.games == 0:
            return 0.0
        return (self.wins / self.games) * 100
    def show_stats(self):
        print()
        print("PLAYER STATISTICS")
        print("------------------------------")
        print("Name:", self.name)
        print("Games:", self.games)
        print("Wins:", self.wins)
        print("Losses:", self.losses)
        print("Total points:", self.points)
        print("Best score:", self.best_score)
        print("Current streak:", self.current_streak)
        print("Best streak:", self.best_streak)
        print("Win rate:", round(self.win_rate(), 1), "%")
        print()
        print("Achievements:")
        if len(self.achievements) == 0:
            print("None yet")
        else:
            for item in self.achievements:
                print("-", item)

def get_name():
    while True:
        name = input("Enter your name: ").strip()
        if name != "":
            return name
        print("Please enter a name.")
def get_menu_choice():
    while True:
        print()
        print("MAIN MENU")
        print("1. Play")
        print("2. Statistics")
        print("3. How to Play")
        print("4. Game History")
        print("5. Two Player Challenge")
        print("6. Exit")
        choice = input("Choose 1-6: ").strip()
        if choice in ("1", "2", "3", "4", "5", "6"):
            return choice
        print("That ain't a choice bro.")
def get_difficulty():
    while True:
        print()
        print("CHOOSE DIFFICULTY")
        for number, info in DIFFICULTIES.items():
            print(
                number + ".",
                info["name"],
                "(1 to " + str(info["maximum"]) + ")"
            )
        choice = input("Choose 1-3: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Please enter 1, 2, or 3.")
def get_guess(maximum):
    while True:
        answer = input(
            "Guess a number from 1 to " + str(maximum) +
            " (or type H for a hint): "
        ).strip()
        if answer.lower() == "h":
            return "hint"
        try:
            guess = int(answer)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if guess < 1:
            print("Dawg, read the instructions.")
            continue
        if guess > maximum:
            print("Dawg, read the instructions.", maximum)
            continue
        return guess
def ask_play_again():
    while True:
        answer = input("Play another round? (y/n): ").lower().strip()
        if answer == "y" or answer == "yes":
            return True
        if answer == "n" or answer == "no":
            return False
        print("Please type y or n.")

def give_hint(secret, hint_number, maximum):
    print()
    if hint_number == 1:
        if secret % 2 == 0:
            print("HINT: The secret number is even.")
        else:
            print("HINT: The secret number is odd.")
    elif hint_number == 2:
        middle = maximum // 2
        if secret <= middle:
            print("HINT: The number is", middle, "or less.")
        else:
            print("HINT: The number is greater than", middle)
    else:
        print("No way I'm giving you more help.")
def calculate_score(attempts_left, hints_used, difficulty):
    score = 10
    if difficulty == "Normal":
        score += 10
    elif difficulty == "Hard":
        score += 20
    score += attempts_left * 5
    score -= hints_used * 3
    if score < 1:
        score = 1

    return score

def show_previous_guesses(guesses):
    print()
    print("Your guesses so far:")

    if len(guesses) == 0:
        print("You have not guessed yet.")
        return

    for position in range(len(guesses)):
        print(position + 1, ":", guesses[position])

def check_guess(guess, secret):
    if guess == secret:
        return "correct"

    elif guess < secret:
        return "higher"

    else:
        return "lower"


def play_round(player):
    settings = get_difficulty()

    difficulty = settings["name"]
    maximum = settings["maximum"]
    attempts = settings["attempts"]

    secret = random.randint(1, maximum)

    guesses = []

    used_numbers = set()

    attempts_left = attempts
    hints_used = 0

    won = False

    last_guess = None

    print()
    print("I have chosen a secret number!")
    print("Difficulty:", difficulty)
    print("Range: 1 to", maximum)
    print("Attempts available:", attempts)
    print("Type H if you want an extra hint.")
    print()

    while attempts_left > 0:
        print("Attempts remaining:", attempts_left)
        answer = get_guess(maximum)

        if answer == "hint":
            if hints_used < 2:
                hints_used += 1
                give_hint(secret, hints_used, maximum)
            else:
                print("I'm not giving you anymore hints.")

            continue

        guess = answer

        if answer is None:
            continue

        guess = answer

        if guess in used_numbers:
            print("You already guessed that number.")
            print("Choose a different number.")
            continue

        used_numbers.add(guess)
        guesses.append(guess)


        last_guess = guess
        attempts_left -= 1

        if answer is None:
            continue

        guess = answer
        result = check_guess(guess, secret)

        if result == "correct":
            won = True
            print()
            print("So lucky! The secret number was", secret)
            break

        elif result == "higher":
            print("Undershooting, try higher.")

        else:
            print("Overshooting, try lower.")

        print()
        show_previous_guesses(guesses)
        print()

    print()
    print("------------------------------")
    print("ROUND RESULTS")
    print("------------------------------")

    if won:
        score = calculate_score(
            attempts_left,
            hints_used,
            difficulty
        )

        player.add_win(score, difficulty)

        print("You're truly Lucky!")
        print("Points earned:", score)

    else:
        player.add_loss()
        print("Today just wasn't your day.")
        print("The secret number was:", secret)

    print("Difficulty:", difficulty)
    print("Hints used:", hints_used)
    print("Number of guesses:", len(guesses))
    print("Last guess:", last_guess)

    show_previous_guesses(guesses)
    player.history.append({
        "difficulty": difficulty,
        "won": won,
        "guesses": guesses.copy(),
        "hints": hints_used,
        "score": score if won else 0
    })
    print("------------------------------")


def show_history(player):
    print()
    print("GAME HISTORY")
    print("------------------------------")
    if len(player.history) == 0:
        print("Dude, you have to play the game first.")
        return
    number = 1
    for game in player.history:
        print("Round:", number)
        print("Difficulty:", game["difficulty"])
        if game["won"]:
            print("Result: Win")
        else:
            print("Result: Loss")
        print("Score:", game["score"])
        print("Hints:", game["hints"])
        print("Guesses:", game["guesses"])
        print("------------------------------")
        number += 1

def show_level_results(player):
    print()
    print("RESULTS BY DIFFICULTY")
    for level in DIFFICULTY_NAMES:
        games = 0
        wins = 0
        total = 0
        for game in player.history:
            if game["difficulty"] == level:
                games += 1
                total += game["score"]
                if game["won"]:
                    wins += 1
        print(level)
        print("Games:", games)
        print("Wins:", wins)
        print("Points:", total)
        if games > 0:
            print("Win rate:", round(wins / games * 100, 1), "%")
        else:
            print("Win rate: 0%")

def show_quick_help():
    print()
    print("QUICK TIPS")
    print("Start with Easy if you want to get the ropes.")
    print("A low guess means the secret number is higher.")
    print("A high guess means the secret number is lower.")
    print("Typing H gives you an extra hint.")
    print("You can use two hints per round.")
    print("Repeated guesses don't use an attempt.")
    print("Points increase when you have attempts left.")
    print("You can check your past games in Game History.")

def show_instructions():
    print()
    print("HOW TO PLAY")
    print("------------------------------")
    print("1. Select Play from the menu.")
    print("2. Choose Easy, Normal, or Hard.")
    print("3. A random number is chosen.")
    print("4. Enter a number to make a guess.")
    print("5. Read the HIGHER or LOWER clue.")
    print("6. Keep guessing until you are lucky.")
    print("7. You lose if your attempts run out.")
    print("8. Type H during a round for a hint.")
    print("9. You may use only two hints.")
    print("10. Correct guesses earn points.")
    print()
    print("DIFFICULTY LEVELS")

    for name in DIFFICULTY_NAMES:
        print("-", name)

    print()
    print("Two Player Challenge is available in the main menu.")
    print("Your statistics last until you exit the program.")
    print("This beginner version does not save to a file.")
    print("------------------------------")


def two_player_game():
    print()
    print("TWO PLAYER CHALLENGE")
    print("Each player tries to guess a number.")
    print("The player with fewer guesses wins.")
    first = get_name()
    second = get_name()
    scores = []
    names = [first, second]
    for name in names:
        print()
        print(name + "'s turn")
        print("Guess a number between 1 and 20.")
        print("You have 7 attempts.")
        secret = random.randint(1, 20)
        attempts = 7
        guesses = []
        won = False
        while attempts > 0:
            print("Attempts left:", attempts)
            answer = get_guess(20)
            if answer == "hint":
                print("You ain't getting hints on this one pal.")
                continue
            if answer in guesses:
                print("Dude, lock in, you already guessed this.")
                continue
            guesses.append(answer)
            attempts -= 1
            result = check_guess(answer, secret)
            if result == "correct":
                won = True
                print("Lucky!")
                break
            elif result == "higher":
                print("Guess higher.")
            else:
                print("Guess lower.")
        if won:
            print(name, "used", len(guesses), "guesses.")
            scores.append(len(guesses))
        else:
            print("The number was", secret)
            scores.append(8)
    print()
    print("CHALLENGE RESULTS")
    print(first + ":", scores[0], "guesses")
    print(second + ":", scores[1], "guesses")
    if scores[0] == 8 and scores[1] == 8:
        print("Neither player won.")
    elif scores[0] < scores[1]:
        print(first, "wins the game!")
    elif scores[1] < scores[0]:
        print(second, "wins the game!")
    else:
        print("You both tied!")
    print("Return to the main menu to play again.")


def main():
    print("=" * 40)
    print(GAME_NAME)
    print("=" * 40)

    name = get_name()

    player = Player(name)

    print()
    print("Welcome,", player.name + "!")
    print("Try to guess the correct number.")

    show_quick_help()
    running = True

    while running:
        choice = get_menu_choice()

        if choice == "1":
            keep_playing = True

            while keep_playing:
                play_round(player)
                keep_playing = ask_play_again()

        elif choice == "2":
            player.show_stats()
            show_level_results(player)

        elif choice == "3":
            show_instructions()

        elif choice == "4":
            show_history(player)

        elif choice == "5":
            two_player_game()

        elif choice == "6":
            print()
            print("Thanks for playing,", player.name + "!")
            print("Final points:", player.points)
            running = False

    print("Game closed.")



if __name__ == "__main__":
    main()
