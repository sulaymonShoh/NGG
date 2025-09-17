import sys
import time

from colorama import init
from termcolor import cprint, colored

# enable colorama
init(autoreset=True)

start = 0
end = 10
secret_number = None
attempts = 5
win = False


def initialization():
    cprint("Starting NGG...\n", "cyan", )
    time.sleep(3)
    cprint(" NUMBER GUESSING GAME v1.0 ", "white", "on_green", attrs=["bold"])
    cprint("Welcome to the Number Guessing Game.\n", "green", attrs=["bold"])
    cprint(
        "The rules are easy:\nYou choose range of numbers, and I pick a number from that range.\nYou need to find the number in 5 attempts to win. Otherwise, you lose.\n",
        "light_grey")
    cprint("Press Enter to start the game...", "cyan", end="")
    input()
    cprint("\n" + "=" * 20 + "\n", "cyan")


def defining_range():
    global start, end
    cprint(" Enter starting and ending point of range: ", "white", "on_blue")

    while True:
        try:
            s = input("Start (0): ")
            e = input("End (10): ")

            # Handle defaults first
            if s.strip() == "":
                s = 0
            else:
                s = int(s)

            if e.strip() == "":
                e = 10
            else:
                e = int(e)

        except ValueError:
            cprint("It looks like you didn't enter a number. Try again.\n", "red", attrs=["bold"], file=sys.stderr)

        else:
            start, end = s, e
            cprint(f"\nWell done!\nNow I'll guess a number between {s} and {e}.\n", "white")
            break


def guess_number():
    import random
    global secret_number
    secret_number = random.randint(start, end)
    time.sleep(1)
    cprint("I guessed a number. Try to find it. \n")


def handle_user_guesses():
    global win
    for i in range(attempts):
        cprint(f"Attempt {i + 1}/{attempts}", "light_blue")
        guess = input("- Enter your guess: ")
        if not guess.isdigit():
            cprint("Please enter a valid number!", "red")
            continue

        guess = int(guess)

        if guess < secret_number:
            cprint("Too low.\n", "magenta")
        elif guess > secret_number:
            cprint("Too high.\n", "magenta")
        else:
            win = True
            break
    else:
        win = False


def end_game():
    if win:
        cprint(f"\nCorrect! The number was {secret_number}. Congrats!", "green", attrs=["bold"])
        cprint(" YOU WIN! ", "white", "on_green", attrs=["bold", "blink"])
    else:
        cprint(f"\nOut of tries! The number was {secret_number}. Better luck next time!", "red", attrs=["bold"])
        cprint(" GAME OVER! ", "white", "on_red", attrs=["bold", "blink"])

    cprint("\n" + "=" * 20 + "\n", "cyan")
    input(colored("Press Enter to end the game", "cyan"))

def closing():
    cprint("\nGame ended", "yellow")


if __name__ == '__main__':
    initialization()
    defining_range()
    guess_number()
    handle_user_guesses()
    end_game()
    closing()
