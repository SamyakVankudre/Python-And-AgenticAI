    # Python Practice — 10 Questions Per Module

    Same modules as before, standardized to exactly 10 questions each. Work module by module, don't skip ahead.

    ---

    ## Module 1 — Variables, Data Types, Operators
    1. Store your name, age, and height in variables and print a sentence using all three with an f-string.
    2. Take two numbers and print their sum, difference, product, quotient, and remainder.
    3. Convert a temperature from Celsius to Fahrenheit and back.
    4. Swap two variables' values without using a third variable.
    5. Given a number, print whether it's even or odd.
    6. Calculate the area and perimeter of a rectangle given width and height.
    7. Write a tip calculator (bill amount + tip % → total, split among N people).
    8. Take a string and print its length, uppercase, lowercase, and reversed version.
    9. Convert minutes into hours and minutes (e.g. 125 → 2h 5m).
    10. Write a BMI calculator given weight (kg) and height (m).s

    ## Module 2 — Strings
    1. Check if a given string is a palindrome (ignore case and spaces).
    2. Count how many vowels are in a string.
    3. Capitalize the first letter of every word in a sentence.
    4. Replace all spaces in a string with underscores.
    5. Count occurrences of each character in a string (without using `Counter`).
    6. Check if two strings are anagrams of each other.
    7. Extract all digits from a string.
    8. Write a basic Caesar cipher (shift each letter by N positions).
    9. Reverse the words in a sentence (not the letters) — e.g. "hi there" → "there hi".
    10. Check if a string starts and ends with the same character.

    ## Module 3 — Control Flow
    1. FizzBuzz: 1–100, multiples of 3 → "Fizz", 5 → "Buzz", both → "FizzBuzz".
    2. Check if a year is a leap year.
    3. Print a multiplication table for a given number.
    4. Find the largest of three numbers without using `max()`.
    5. Print a triangle pattern of stars using nested loops.
    6. Build a number guessing game (random number, user guesses, higher/lower hints).
    7. Calculate factorial using a loop.
    8. Print all prime numbers between 1 and 100.
    9. Write a simple grading system (score → A/B/C/D/F using if/elif).
    10. Print the multiplication tables of 1–10 using nested loops.

    ## Module 4 — Lists, Dicts, Tuples, Sets
    1. Find the largest and smallest number in a list without `min()`/`max()`.
    2. Remove duplicates from a list while preserving order.
    3. Merge two lists and sort the result.
    4. Return only even numbers from a list (loop version, then comprehension version).
    5. Count word frequency in a sentence using a dictionary.
    6. Given a list of dicts (`{"name":..,"age":..}`), sort by age.
    7. Find the intersection and union of two sets.
    8. Flatten a nested list, e.g. `[[1,2],[3,4]]` → `[1,2,3,4]`.
    9. Group a list of words by their first letter into a dict.
    10. Given a list of `(name, score)` tuples, find the name with the highest score.

    ## Module 5 — Functions
    1. Write a function using `*args` that returns their sum.
    2. Write a function using `**kwargs` that prints each key-value pair.
    3. Write a function with a default argument, then call it with an override.
    4. Write a recursive function for factorial.
    5. Write a recursive function for the nth Fibonacci number.
    6. Write a function that returns multiple values (min and max of a list) via tuple.
    7. Write a higher-order function: takes a list and a function, applies it to each element.
    8. Write a decorator that times how long a function takes to run.
    9. Write a decorator that logs a function's arguments and return value.
    10. Write a function that validates an email format (basic check, no regex library needed).

    ## Module 6 — OOP
    1. Create a `BankAccount` class with `deposit()`, `withdraw()`, `balance` — prevent overdrawing.
    2. Create a `Car` class with `make`, `model`, `year`, and a method that describes the car.
    3. Create a `Rectangle` class with `area()` and `perimeter()`.
    4. Create an `Animal` base class and `Dog`/`Cat` subclasses overriding `speak()`.
    5. Add a class attribute that tracks how many instances have been created.
    6. Implement `__str__` and `__repr__` on one of your classes.
    7. Implement `__eq__` so two instances compare by value, not identity.
    8. Create a `Stack` class using a list internally (`push`, `pop`, `peek`, `is_empty`).
    9. Create a `Queue` class using a list internally (`enqueue`, `dequeue`).
    10. Build a `Shape` base class with `Circle`, `Square`, `Triangle` subclasses, each implementing `area()`.

    ## Module 7 — Error Handling
    1. Divide two numbers, handle `ZeroDivisionError` gracefully.
    2. Keep asking for numeric input until valid (handle `ValueError`).
    3. Create a custom `InsufficientFundsError`, raise it in your `BankAccount` class.
    4. Read a file and handle `FileNotFoundError` with a clear message.
    5. Use `try/except/else/finally` in one function; comment what each branch does.
    6. Handle multiple exception types differently in one `try` block.
    7. Write a function that validates a list index before accessing it (handle `IndexError`).
    8. Create a custom exception hierarchy (base `AppError`, subclasses for specific cases).
    9. Write a function that retries an operation up to 3 times before failing, using exception handling.
    10. Log caught exceptions to a file instead of just printing them.

    ## Module 8 — File Handling
    1. Write a list of names to a text file, one per line.
    2. Read that file back and print each name with a line number.
    3. Append a new entry to a file without overwriting existing content.
    4. Parse a comma-separated text file into a list of dicts (no `csv` module yet).
    5. Save a dictionary to a JSON file, then load it back.
    6. Write a log function that appends timestamped messages to `log.txt`.
    7. Count the number of lines, words, and characters in a text file.
    8. Copy the contents of one file into another, transforming text to uppercase.
    9. Read a file and write only the lines containing a specific keyword to a new file.
    10. Use `csv` module to read/write a CSV file of structured records.

    ## Module 9 — Modules & Project Structure
    1. Split a script into `utils.py` (helpers) and `main.py` (uses them).
    2. Create a `requirements.txt`, install it fresh in a new venv.
    3. Organize a small project into `src/`, `tests/`, `README.md`.
    4. Create a package (folder with `__init__.py`) containing 2 modules, import both from `main.py`.
    5. Use `if __name__ == "__main__":` correctly in a script meant to be both run and imported.
    6. Write a `.gitignore` for a Python project (venv, `__pycache__`, `.env`).
    7. Move hardcoded config values into a `.env` file, load with `python-dotenv`.
    8. Add a `pyproject.toml` or `setup.py` skeleton for a small package.
    9. Write a script that imports and uses a third-party package you installed via pip.
    10. Refactor one of your Module 6 OOP projects into multiple files (one class per file).

    ## Module 10 — Comprehensions & Generators
    1. Rewrite 3 earlier loop-based solutions as list comprehensions.
    2. Write a dict comprehension mapping 1–10 to their squares.
    3. Write a set comprehension returning unique word lengths in a sentence.
    4. Write a generator function yielding Fibonacci numbers infinitely.
    5. Write a generator expression lazily filtering even numbers from a large range.
    6. Write a nested list comprehension (e.g. flatten a 2D grid).
    7. Write a comprehension with a conditional expression (if/else inside it).
    8. Compare memory/behavior of a list comprehension vs. the equivalent generator expression.
    9. Write a generator that reads a large file line by line without loading it all into memory.
    10. Chain two generators together (one feeds into the next).

    ## Module 11 — DSA Basics
    1. Two Sum: find two numbers in a list that add up to a target (hash map).
    2. Reverse a list in place without `reverse()`.
    3. Find the first non-repeating character in a string.
    4. Check if a string has balanced parentheses.
    5. Implement binary search on a sorted list.
    6. Find the maximum sum of any contiguous subarray (sliding window).
    7. Merge two sorted lists into one sorted list.
    8. Implement a singly linked list class with `insert`, `delete`, `print_all`.
    9. Check if any value repeats in a list, in one pass, using a set.
    10. Check if a number is prime, then generate all primes up to N (Sieve of Eratosthenes).

    ---

    ## How to use this
    - One module ≈ 1–2 days depending on how fast the problems go.
    - Don't move to the next module until at least 7–8 of the 10 feel comfortable without help.
    - Log anything that took multiple tries — that's your real revision list later.
