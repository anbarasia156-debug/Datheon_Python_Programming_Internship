def create_readme(filename="README.md"):
    readme_content = """# Datheon Python Programming Internship

## Task 1: Hangman Word Guessing Game (Console)
An interactive terminal-based Hangman word guessing game built with Python.

### Features
- Selects a random word from `google-10000-english-no-swears.txt` using `random.choice()`
- Displays masked word progress (`_ A _ H E O N`) using a `set` for guessed letters
- Supports up to 6 wrong attempts with dynamic ASCII gallows art
- Prevents duplicate guess penalties and validates single-letter inputs

### How to Run
```bash
python hangman.py