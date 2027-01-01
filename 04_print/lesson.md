# Display a message with `print()`

## Definition

`print()` is a built-in Python function that displays a message or a value. What the program shows you is its **output**.

## Why It Exists

A value inside a running program isn’t automatically visible to the person using it. `print()` makes that information visible in the terminal. It lets you show the result of a program or check a value while the program runs.

## Anatomy

A **script** is a file of instructions for Python to run. The `.py` ending identifies a Python file. When you run the file, the **Python interpreter** reads and follows the instructions. In VS Code, you can see the output in the **terminal**, the panel where you can enter commands and see their results.

| Part | What it does |
| --- | --- |
| `print` | Names a **built-in function**, a reusable instruction that comes with Python. This one displays information. Write its name in lowercase. |
| `(` and `)` | Open and close the **function call**. Calling a function asks it to do its job. Put what you want to display between the parentheses. |
| `"Ready to learn."` | Gives the function some text. Python calls a piece of text a **string**. The matching quotation marks show where the string starts and ends. |

```python
print("Ready to learn.")
```

The terminal displays this line.

```text
Ready to learn.
```

Python uses the quotation marks to find the text and displays the characters inside them. The period appears because it is part of the string. A call like this ends by moving to the next line.

## Practical Example

Open [hello.py](hello.py) in VS Code. Before running it, read the one line and predict what the terminal will show. `print()` displays the string between the parentheses, including its comma and exclamation point.

```python
print("Hello, world!")
```

Save the file if you edited it, then choose **Run Python File** in the top right of the editor. Look for the greeting in the terminal.

```text
Hello, world!
```

## Common Use Cases

- Display a greeting or instructions at the start of a program.
- Show the answer to a calculation, such as a total or average.
- Check that a new script runs by displaying a short Hello World message.

[Python documentation · `print()`](https://docs.python.org/3/library/functions.html#print) · [Python documentation · Using the interpreter](https://docs.python.org/3/tutorial/interpreter.html)
