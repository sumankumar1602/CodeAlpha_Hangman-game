# Hangman Game

A simple text-based Hangman game where the player guesses a word one letter at a time.

## Goal
Guess the hidden word before running out of incorrect guesses.

## Features
- 5 predefined words to choose from (randomly selected each game)
- Maximum of 6 incorrect guesses allowed
- ASCII hangman drawing that grows with each wrong guess
- Input validation (single letters only, no duplicate guesses)
- "Play again" option after each round

## Key Concepts Used
`random`, `while` loop, `if-else`, strings, lists

## How to Run
```bash
python3 hangman.py
```

## How to Play
1. The game picks a random word and shows blanks for each letter.
2. Enter one letter at a time to guess.
3. Correct guesses reveal the letter's position(s) in the word.
4. Incorrect guesses reduce your remaining attempts (starting at 6).
5. Win by guessing the full word before running out of attempts.

## Customization
Add or remove words by editing the `WORD_LIST` list at the top of `hangman.py`.
