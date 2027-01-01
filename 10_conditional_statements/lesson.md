# Choose what runs with `if`, `elif`, and `else`

## Definition

A **conditional statement** lets a program choose which instructions to run. Each possible path through the decision is a **branch**.

## Why It Exists

A program needs a way to choose what to do based on the information it has. A conditional statement uses the result of a test to decide which instructions run. That lets the same program take a different action when the test gives a different answer.

## Anatomy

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

### Check another condition with `elif`

`elif` is short for “else if.” Use it to check another condition when the earlier checks all give `False`. Line up `elif` with `if` and `else`, put the condition after `elif`, and end the line with a colon. Indent the instructions for that branch by four spaces.

```python
score = 84

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
else:
    print("Below 80")
```

Python checks the conditions from top to bottom. With `score` set to `84`, `score >= 90` gives `False`, so Python checks `score >= 80`. That gives `True`, so Python runs the `elif` block and displays `Grade B`.

The first condition that gives `True` decides which block runs. A score of `90` meets both cutoffs. The higher cutoff comes first so Python displays `Grade A` and skips the `elif` check. With a score of `79`, both conditions give `False`, so `else` displays `Below 80`.

You can add more `elif` branches after `if`. If you include `else`, put it last.

## Practical Example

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

### Give an exact fit its own message

Keep the two variable assignments and replace the decision with the code below. First, use `<` to check whether there is too little time. If that check gives `False`, use `elif` with `==` to check for an exact fit. The `else` branch handles the remaining case, when there is time to spare. Each indented `print()` displays the message for its branch.

```python
if available_minutes < movie_minutes:
    print("The movie does not fit.")
elif available_minutes == movie_minutes:
    print("The movie fits exactly.")
else:
    print("The movie fits with time to spare.")
```

Keep `movie_minutes` at `90`. Set `available_minutes` to each value below and run the file again.

| `available_minutes` | Branch that runs | Output |
| --- | --- | --- |
| `89` | `if` | `The movie does not fit.` |
| `90` | `elif` | `The movie fits exactly.` |
| `91` | `else` | `The movie fits with time to spare.` |

## Common Use Cases

- Accept or reject a package based on its weight.
- Choose a grade based on several score cutoffs.
- Decide whether to apply a discount when an order reaches a minimum amount.

[Python documentation · `if` statements](https://docs.python.org/3/reference/compound_stmts.html#the-if-statement) · [Python documentation · Four-space indentation](https://docs.python.org/3/tutorial/controlflow.html#intermezzo-coding-style)
