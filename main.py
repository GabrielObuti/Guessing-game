import random
import pygame
import threading

pygame.mixer.init()


def valid_input():
    while True:
        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1:
            print("Please type only ONE character!")
        elif not guess.isalpha():
            print("Please type ONLY letters!")
        else:
            return guess


def play_sound(file_path):
    try:
        pygame.mixer.Sound(file_path).play()
    except:
        pass


def play_game():
    threading.Thread(target=play_sound, args=("sounds/game_start.mp3",), daemon=True).start()

    user_name = input("Please insert your name here: ")
    print(f"\nWelcome to the Guessing Game, {user_name}!")
    print("Try to guess the word, Good Luck!")

    words = ['television', 'infrastructure', 'computer', 'mario',
             'keyboard', 'plastic', 'jewelry', 'thundercats',
             'rosemary', 'pan', 'dodgeball', 'minecraft']

    word = random.choice(words)

    guesses = set()
    turns = 13

    while turns > 0:

        guess = valid_input()

        if guess in guesses:
            print("\nYou've already tried this word!")
            print(f"You still have {turns} turns!")
            continue

        guesses.add(guess)

        if guess in word:
            threading.Thread(target=play_sound, args=("sounds/right_answer.mp3",), daemon=True).start()

        wrong = 0
        for char in word:
            if char in guesses:
                print(char, end=" ")
            else:
                wrong += 1
                print("_", end=" ")
        print()

        if wrong == 0:
            print("\nYou got it!")
            print(f"The word was: {word}")
            threading.Thread(target=play_sound, args=("sounds/win.mp3",), daemon=True).start()
            break

        if guess not in word:
            turns -= 1
            print("❌ Wrong answer!")
            print(f"You still have {turns} turns!")
            threading.Thread(target=play_sound, args=("sounds/wrong_answer.mp3",), daemon=True).start()

            if turns == 0:
                print("\n💀 You Loose!")
                print(f"The word was: {word}!")
                threading.Thread(target=play_sound, args=("sounds/game_over.mp3",), daemon=True).start()


while True:
    play_game()
    play_again = input("\nDo you wanna play again? (y/n): ")
    if play_again == 'y':
        threading.Thread(target=play_sound, args=("sounds/play_again.mp3",), daemon=True).start()
    else:
        print("\nThank you for playing! See you next time!")
        break
