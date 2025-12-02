import random
import time
import sys
import json
from pathlib import Path

SCORES_FILE = Path("scores.json")
# -------------------------------------UTILITIES-------------------------------------- #

def slow_print(text, delay=0.015):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def color(text, code):
    return f"\033[{code}m{text}\033[0m"
GREEN = "92"
RED = "91"
CYAN = "96"
YELLOW = "93"
MAGNETA = "95"
# ----------------------------------SCOREBOARD------------------------------- #

def load_scores():
    if SCORES_FILE.exists():
        try:
            return json.loads(SCORES_FILE.read_text())
        except:
            return {}
    return {}

def save_score(mode, attempts):
    scores = load_scores()
    scores.setdefault(mode, [])
    scores[mode].append (attempts)
    SCORES_FILE.write_text(json.dumps(scores, indent=4))

def show_scoreboard():
    scores = load_scores()
    if not scores:
        print(color("\nNo past scores yet.\n", YELLOW))
        return
    print(color("\n📊 SCOREBOARD", MAGNETA))
    for mode, attempts_list in scores.items():
        avg = sum(attempts_list) / len(attempts_list)
        best = min(attempts_list)
        print(color(f"• {mode} → Played: {len(attempts_list)},Best: {best}, Avg: {avg:.2f}", CYAN))

#-----------------------------------GAME CLASS------------------------------#
class NumberGuessGame:
    DIFFICULTIES = {
    "1": ("Easy", 10, 5),
    "2": ("Medium", 50 , 7),
    "3": ("Hard", 100, 10),
    "4": ("Extreme", 500, 12),
    "5": ("Nightmare", 1000, 15)
    }

    def __init__(self):
        pass
    
    def choose_difficulty(self):
        slow_print(color("\nChoose Difficulty:", CYAN))
        for key, (name, rng, attempts) in self.DIFFICULTIES.items():
            print(color(f"{key}. {name:< 10} → Range: 1-{rng},Attempts: {attempts}", YELLOW))

        while True:
            choice = input(color("\nEnter difficulty (1-5): ",
CYAN)).strip()
            if choice in self.DIFFICULTIES:
                return self.DIFFICULTIES[choice]
            print(color("Invalid choice. Select 1-5.", RED))

    def get_guess(self):
        while True:
            guess = input(color("Enter your guess: ",
CYAN)).strip()
            if guess.isdigit():
                return int(guess)
            print(color("Please enter a valid number.", RED))
    
    def play(self):
        mode, max_range, max_attempts = self.choose_difficulty()
        secret = random.randit(1, max_range)
        attempts_used = 0

        slow_print(color(f"\nI'm thinking of a number between 1 and {max_range}...", 
CYAN))

        while attempts_used < max_attempts:
            guess = self.get_guess( )
            attempts_used += 1

        if guess < secret:
            print(color("Too low! ⚠️", YELLOW))
        elif guess > secret:
            print("Too high! ⚠️", YELLOW)
        else:
            print(color(f"\n🎉 Correct! You guessed it in {attempts_used}attempts!",
GREEN))
            save_score(mode, attempts_used)
            return

        remaining = max_attempts - attempts_used
        print(color(f"Attempts left: {remaining}\n", MAGNETA))
   
        print(color("\n💀 Out of attempts! You lost.", RED))
        print(color(f"The number was {secret}\n", YELLOW))
#------------------------------------MAIN LOOP------------------------------------#

def play_again():
    while True:
        ans = input(color("Play again? (y/n): ", CYAN)).lower()
    if ans in ("n", "no"): return False
    if ans in ("y", "yes"): return True
    print(color("Enter 'y' or 'n'.", RED))

def main():
    slow_print(color("\n🎮 ADVANCED NUMBER GUESSING GAME", GREEN))
    show_scoreboard() 

    while True:
        game = NumberGuessGame()
    game.play
    if not play_again():
        slow_print(color("\nThanks for playing! Goodbye👋", CYAN))
        sys.exit()

if __name__=="__main__":
    main()




        
