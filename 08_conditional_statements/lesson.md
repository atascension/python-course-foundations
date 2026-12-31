# Choose what runs with `if` and `else`

A program can do different things in different situations. Use a **conditional statement** when a decision controls which instructions run. For example, you might check whether a package is within a weight limit before accepting it.

## Read the decision

The test Python checks is the **condition**. Here, a comparison asks whether `4` is less than `5` and gives a Boolean result. A **block** is a group of instructions that belong together. **Indentation**, the spaces at the start of a line, tells Python which instructions belong to a block. We use four spaces for each instruction inside a block.

```python
if 4 < 5:
    print("Below the limit.")
else:
    print("At or above the limit.")
```

| Part | What it does |
| --- | --- |
| `if` | Starts the decision and tells Python to check the condition that follows. |
| `4 < 5` | Is the condition. It gives `True` because four is smaller than five. |
| `:` | Marks the end of the `if` line and the `else` line. Each colon is followed by an indented block. |
| `print("Below the limit.")` | Is indented under `if`. It runs when the condition gives `True`. |
| `else` | Lines up with `if` and introduces what should happen otherwise. It has no condition of its own. |
| `print("At or above the limit.")` | Is indented under `else`. It runs when the condition gives `False`. |

Python runs one of the two blocks. Here it runs the first one.

```text
Below the limit.
```

If you change `4` to `5`, the comparison gives `False`. The `else` block runs and the output is `At or above the limit.`

## Code along with a movie decision

Open [conditional_statements.py](conditional_statements.py). First, give the time available and the movie length separate names. Then check whether the time available is at least as long as the movie. Write one indented message for each outcome.

```python
available_minutes = 89
movie_minutes = 90

if available_minutes >= movie_minutes:
    print("The movie fits.")
else:
    print("The movie does not fit.")
```

Before you run the file, predict what happens when you have 89 minutes. The condition gives `False` because 89 is less than 90, so Python runs the `else` block.

```text
The movie does not fit.
```

Change `available_minutes` to `90` and run it again. The `>=` operator includes equality. At exactly 90 minutes, the condition gives `True` and the `if` block runs.

```text
The movie fits.
```

[Python documentation · `if` statements](https://docs.python.org/3/reference/compound_stmts.html#the-if-statement) · [Python documentation · Four-space indentation](https://docs.python.org/3/tutorial/controlflow.html#intermezzo-coding-style)
