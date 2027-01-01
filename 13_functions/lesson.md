# Name and reuse a task with a function

## Definition

A **function** is a reusable block of code that performs a specific task. You’ve already called built-in functions such as `print()` and `input()`. In this lesson, you’ll give a function of your own a name and call it.

A **parameter** is a name you write inside the parentheses when you define a function. When you call the function with a value, the code inside the function uses that name to work with the value you supplied.

## Why It Exists

Copying the same task into several parts of a program makes each copy a separate place to update. A function keeps the instructions in one place so the program can call the task whenever it’s needed. Each call can supply the value it needs, and changes to the task apply wherever it’s called.

## Anatomy

### Define the task

Say a workshop reserves ten extra minutes for cleanup. The function `add_ten` can take the planned minutes and give you the total. A **function definition** tells Python the name of the task and what to do when you call it.

```python
def add_ten(minutes):
    return minutes + 10
```

| Part | What it does |
| --- | --- |
| `def` | Starts a function definition. |
| `add_ten` | Is the function name you use to call it. |
| `(minutes)` | The parentheses contain `minutes`, the parameter for the starting number of minutes. |
| `:` | Ends the definition's first line. The indented instructions below belong to the **function body**. |
| `return minutes + 10` | Adds ten to `minutes`. `return` ends the call and sends the result back to the line that called the function. |

Run the definition by itself and the terminal shows no output. Python defines the function. It runs the body when you call it.

### Call the function and keep the result

Write the function name followed by parentheses. Put the value you want to give the function inside. This value is the **argument**. In `add_ten(5)`, `5` is the argument and `minutes` is the parameter that receives it during the call.

```python
total_minutes = add_ten(5)
```

With the definition above this line, Python calls `add_ten`, uses `5` for `minutes`, and calculates `5 + 10`. The **return value** is the result the call gives back. Here `=` assigns that result, `15`, to `total_minutes`. The terminal stays blank until you ask to display it.

## Practical Example

Open [functions.py](functions.py). Define `add_ten` first. Below the definition, at the left margin, call it with `5` and save the result. In the last line, give that result to `print()` so it appears in the terminal.

```python
def add_ten(minutes):
    return minutes + 10


total_minutes = add_ten(5)
print(total_minutes)
```

```text
15
```

Predict the result if you change only the argument to `25`. Run it again and look for `35`. The same function works with the new starting value because `minutes` receives the value supplied by each call.

## Common Use Cases

- Apply the same discount calculation to several prices.
- Convert several measurements using the same rule.
- Give a task a name, such as calculating the total time for a session, so you can call it wherever you need the result.

[Python documentation · Defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) · [Python documentation · `return`](https://docs.python.org/3/reference/simple_stmts.html#the-return-statement)
