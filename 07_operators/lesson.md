# Add and compare numbers with operators

## Definition

An **operator** is a symbol that tells Python what operation to perform. **Arithmetic operators** perform calculations. **Comparison operators** check how two values relate and give a true-or-false answer for the numbers in this lesson.

## Why It Exists

Python needs an instruction for what to do with the values it has. An arithmetic operator tells it which calculation to perform. A comparison operator tells it which relationship to check so the program can use the true-or-false result.

## Anatomy

The code-along uses `+`, `==`, `<`, and `>=`. Use the tables to look up the other symbols as you need them.

### Add two numbers

The arithmetic operator `+` adds the number on its left to the number on its right. In `2 + 3`, those numbers are `2` and `3` and the result is `5`. When you put a calculation inside the parentheses of `print()`, Python works out the result first and then displays it.

```python
print(2 + 3)
```

```text
5
```

#### Arithmetic operators

Try one `print()` call at a time. Python does the calculation inside the parentheses and displays the result.

| Symbol | Name | What it does | Example | Output |
| --- | --- | --- | --- | --- |
| `+` | Addition | Adds the two numbers. | `print(7 + 2)` | `9` |
| `-` | Subtraction | Takes the right number away from the left number. | `print(7 - 2)` | `5` |
| `*` | Multiplication | Multiplies the numbers. Seven times two is two groups of seven. | `print(7 * 2)` | `14` |
| `/` | Division | Divides the left number by the right number. With two integers, the result is a `float`. | `print(7 / 2)` | `3.5` |
| `//` | Floor division | Divides and rounds down to the whole number at or below the result. Here, `3.5` rounds down to `3`. | `print(7 // 2)` | `3` |
| `%` | Modulo | Gives the remainder after division. Two fits into seven three times, with one left over. | `print(7 % 2)` | `1` |
| `**` | Exponentiation | Raises the left number to the power on the right. Here, two to the third power is two times two times two. | `print(2 ** 3)` | `8` |

### Compare two values

A **comparison** asks a question about two values. It produces a Boolean result, `True` when the comparison holds and `False` when it does not. `=` assigns a value to a name. `==` checks whether two values are equal.

Read each call on its own. Python compares the two numbers inside the parentheses, then `print()` displays the resulting Boolean value.

#### Comparison operators

| Symbol | Name | What it asks | Example | Output |
| --- | --- | --- | --- | --- |
| `==` | Equal to | Do the numbers have the same value? | `print(8 == 9)` | `False` |
| `!=` | Not equal to | Do the numbers have different values? | `print(8 != 9)` | `True` |
| `<` | Less than | Is the left number smaller? | `print(8 < 9)` | `True` |
| `<=` | Less than or equal to | Is the left number smaller or exactly equal? | `print(8 <= 8)` | `True` |
| `>` | Greater than | Is the left number larger? | `print(8 > 9)` | `False` |
| `>=` | Greater than or equal to | Is the left number larger or exactly equal? | `print(45 >= 45)` | `True` |

`8 == 9` gives `False` because eight and nine are different. `8 < 9` gives `True` because eight is smaller. `45 >= 45` gives `True` because both numbers are 45 and the comparison includes equality.

## Practical Example

Open [operators.py](operators.py). Give the pages already read and the extra pages their own names. On the third line, Python looks up both numbers, adds them, and assigns the result to `total_pages`. The first `print()` call displays that total.

```python
pages_read = 10
extra_pages = 5
total_pages = pages_read + extra_pages
print(total_pages)
```

Below those lines, check whether the total is exactly 15, below 20, and at least 15. In each call, Python looks up `total_pages` before making the comparison.

```python
print(total_pages == 15)
print(total_pages < 20)
print(total_pages >= 15)
```

Predict the four lines, then run the file. The total is 15, so it meets all three comparisons.

```text
15
True
True
True
```

Change `extra_pages` to `10` and run it again. The total is now `20`. It is neither exactly 15 nor below 20. It is at least 15, so only the last comparison gives `True`.

## Common Use Cases

- Add the amounts on a receipt to get a total.
- Compare two counts to see whether they are equal.
- Check whether a number falls below a limit or reaches a minimum.

[Python documentation · Arithmetic operators](https://docs.python.org/3/reference/expressions.html#binary-arithmetic-operations) · [Python documentation · Exponentiation](https://docs.python.org/3/reference/expressions.html#the-power-operator) · [Python documentation · Value comparisons](https://docs.python.org/3/reference/expressions.html#value-comparisons)
