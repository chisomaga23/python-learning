# Python learning: beginner to healthcare applications

A step-by-step path from your first Python program to functional programming and
full-stack application development, with healthcare-inspired practice projects.
Work through the stages in order, type the examples yourself, and change them
until you understand what each line does.

## Getting started

1. Install Python 3 from [python.org](https://www.python.org/downloads/).
2. Open a terminal and check that Python is available:

   ```bash
   python --version
   ```

   On some systems, use `python3 --version` instead.
3. Make a folder for your practice files. Save each exercise as a `.py` file and
   run it with `python filename.py` (or `python3 filename.py`).
4. If you get stuck, read the error from the bottom up, check spelling and
   indentation, then make one change and run the program again.

You do not need prior programming experience. A few short practice sessions
each week are more useful than trying to learn everything at once.

## Learning path

### 1. First steps and basic syntax

Learn how Python reads instructions, how indentation groups code, and how to
print a result. Then practice variables and the basic types: text (`str`),
whole numbers (`int`), decimal numbers (`float`), and yes/no values (`bool`).

```python
clinic_name = "Sample Clinic"
appointments_today = 12
print(f"{clinic_name} has {appointments_today} appointments today.")
```

An f-string puts the value of a variable inside text. Change the clinic name
and number, then run the program again.

**Practice:** Make a program that stores a fictional clinic name, opening time,
and number of available rooms, then prints a one-line summary.

### 2. Decisions, repetition, and functions

Use `if` / `elif` / `else` to choose what happens, and `for` or `while` loops to
repeat work. Write functions to give a task a name and make it reusable.
Function parameters are inputs; `return` sends a result back.

```python
def appointments_remaining(capacity, booked):
    return capacity - booked


remaining = appointments_remaining(20, 12)
if remaining > 0:
    print(f"{remaining} appointment slots remain.")
else:
    print("No appointment slots remain.")
```

**Practice:** Write a function that calculates how many supply items remain
after a fictional number have been used. Try zero, a typical amount, and an
amount larger than the starting stock.

### 3. Collections, files, errors, and tests

Group related values in lists and dictionaries. Learn to read and write simple
files, handle expected errors with `try` / `except`, and check behavior with
assertions and Python's `unittest` module.

**Practice:** Store a list of fictional supply names and quantities, display
the low-stock items, and write tests for the function that finds them.

### 4. Organize a small application

Split a growing program into modules and reusable functions. Learn classes and
objects when data and the actions that use it belong together. Use Git to save
checkpoints so you can review or undo changes.

**Project:** Build a command-line supply tracker that can list items, add
stock, and report low stock. Keep the data fictional and local while learning.

### 5. Functional programming

Functional programming emphasizes small functions that transform inputs into
outputs. Practice:

- **Pure functions:** the same input gives the same output, without changing
  unrelated state.
- **Immutability:** create updated values instead of unexpectedly changing
  shared data.
- **Composition:** combine small functions to perform a larger task.
- **Comprehensions, `map`, and `filter`:** transform or select items from a
  collection.

For example, this list comprehension creates a new list and leaves the original
unchanged:

```python
quantities = [4, 12, 2, 9]
low_stock = [quantity for quantity in quantities if quantity < 5]
print(low_stock)  # [4, 2]
```

**Practice:** Write and test pure functions to normalize fictional supply
names, select items below a threshold, and calculate a total. Try expressing
the selection with both a comprehension and `filter`.

### 6. Web applications and full-stack development

Build up from the supply tracker rather than starting with a large framework:

1. Learn basic HTML for page structure, CSS for presentation, and JavaScript
   for browser interactions.
2. Learn how a web server receives a request and returns a response. Use a
   beginner-friendly Python framework such as Flask or FastAPI to add routes.
3. Create API endpoints that accept and return JSON, and have a simple
   browser interface call them.
4. Learn SQL and use a local development database to store application data.
   Validate inputs and handle errors at each boundary.
5. Add automated tests, then learn deployment, logging, backups, and
   configuration before making an application available to others.

**Project:** Turn the fictional supply tracker into a small web app. Start
with a page that lists supplies; add one feature at a time, such as a low-stock
filter or an endpoint that returns supply counts.

### 7. Healthcare software and responsible next steps

Apply the same skills to non-clinical workflows such as equipment inventory,
staff scheduling, or appointment administration. Learn about privacy,
accessibility, security, audit trails, and the regulations that apply in your
region before handling real healthcare information.

Use synthetic data only in practice projects. Do not put real patient
information, credentials, or other sensitive data in this repository. A
learning project is not a clinical system: do not use it to diagnose, triage,
recommend treatment, or make decisions about patient care.

Once you are comfortable with Python, testing, and data handling, explore
statistics and machine learning as a separate learning stage. Healthcare AI
requires appropriate expertise, representative and lawfully handled data,
validation, and human oversight; a tutorial model is not suitable for care.

## A good routine for every project

1. Describe the smallest useful behavior in plain language.
2. Write a few example inputs and expected outputs.
3. Implement one small function or feature.
4. Run it and test normal, empty, and unexpected inputs.
5. Refactor only after it works, then write down what you learned.

Keep projects small, ask questions, and revisit earlier exercises as your
understanding grows. The goal is to build reliable habits along with Python
skills.
