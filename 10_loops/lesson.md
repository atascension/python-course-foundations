# Repeat instructions with `for` and `while`

A **loop** repeats a block of instructions. Use a `for` loop when you want to do something with each item in a list. Use a `while` loop when you want to repeat a step as long as a condition holds. Each pass through the repeated block, or **loop body**, is called an **iteration**.

## Go through a list with `for`

Read `for color in colors` as “for each color in the list, do the indented step.” The word `in` connects `color`, the **loop variable**, to `colors`, the list Python takes items from. Python assigns the current item to the loop variable at the start of each pass. The colon ends the first line of the loop, and the indented line belongs to its body.

```python
colors = ["red", "blue"]
for color in colors:
    print(color)
```

On the first pass, `color` holds `"red"` and `print(color)` displays it. On the second pass, `color` holds `"blue"` and the same line displays the new value. The loop ends when there are no more items.

```text
red
blue
```

### Update a running total

A **running total** keeps the sum so far. To update it, put the addition on the right of `=`. Python first reads the old value on the right and does the calculation. Then it assigns the result to the name on the left.

```python
total_minutes = 0
total_minutes = total_minutes + 15
print(total_minutes)
```

Python uses `0` when it reads `total_minutes + 15`. Then it reassigns `total_minutes` to `15`. The output is `15`.

### Code along with session lengths

Start [loops.py](loops.py) with the list from the previous lesson. Set `total_minutes` to zero because you have yet to add a session. Use `for` to take each `session_minutes` from the list and add it to the total. Put the display line at the left margin, outside the loop body, so it runs once after both passes.

```python
session_lengths = [15, 20]
total_minutes = 0
for session_minutes in session_lengths:
    total_minutes = total_minutes + session_minutes
print(total_minutes)
```

| Pass | Value in `session_minutes` | How `total_minutes` changes |
| --- | --- | --- |
| First | `15` | `0 + 15` gives `15`. |
| Second | `20` | `15 + 20` gives `35`. |

After the loop, `print(total_minutes)` displays `35`.

## Repeat while a condition holds

`while` tells Python to check a condition before every pass. It runs the indented body when the condition gives `True`. When the condition gives `False`, it skips the body and moves past the loop. A **counter** is a variable that tracks how many times something has happened. Updating a counter inside the loop can make the condition become false so the loop stops.

```python
repeats = 0
while repeats < 1:
    print("Ready")
    repeats = repeats + 1
```

`repeats` starts at `0`. Since `0 < 1` gives `True`, Python displays `Ready` and adds one to `repeats`. It then checks `1 < 1`, which gives `False`. The output is one line, `Ready`. Both indented instructions are part of the loop body.

### Code along with a counter

Below the first example in [loops.py](loops.py), set `counter` to zero. Use `while` with the condition `counter < 2`, then end that line with a colon. Indent the display and update lines. Put the display first so you see the current number before Python adds one.

```python
counter = 0
while counter < 2:
    print(counter)
    counter = counter + 1
```

| Value at the check | Does `counter < 2` give `True`? | What happens |
| --- | --- | --- |
| `0` | Yes | Displays `0` and updates `counter` to `1`. |
| `1` | Yes | Displays `1` and updates `counter` to `2`. |
| `2` | No | The loop stops. |

Run the full file. The first line is the session total. The next two lines come from the `while` loop.

```text
35
0
1
```

[Python documentation · `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements) · [Python documentation · `while` statements](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement)
