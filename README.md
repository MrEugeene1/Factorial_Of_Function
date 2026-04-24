# Factorial Function in Python

This project is a Python script that calculates the factorial of a number.
It is designed as a beginner-friendly practice project for functions, loops, and input handling.

## Overview

The program in [factorial_function.py](factorial_function.py) includes:

1. A factorial function with input validation.
2. User input from the terminal.
3. Output for valid and invalid cases.
4. A small test loop for values from 1 to 5.

## What Is Factorial

The factorial of a non-negative integer n is:

- n! = n x (n - 1) x (n - 2) x ... x 1
- 0! = 1

Examples:

- 5! = 120
- 3! = 6
- 1! = 1

## Function Details

### factorial_function(n)

Purpose:

- Computes factorial for non-negative integers.

Behavior:

- Returns `None` when n is negative.
- Returns `1` when n is 0 or 1.
- Uses a loop to compute factorial for n >= 2.

## How to Run

From the project folder, run:

```bash
python factorial_function.py
```

The script will ask for a number and then print the result.

## Example Output

For input `5`, expected output is:

```text
The factorial of 5 is 120.
```

For input `-3`, expected output is:

```text
Factorial is not defined for negative numbers.
```

## Learning Objectives

This project helps you practice:

- writing and calling functions
- handling user input
- validating input values
- using `for` loops for repeated multiplication
- returning values based on conditions

## File

- [factorial_function.py](factorial_function.py): main script containing factorial logic and sample tests.
