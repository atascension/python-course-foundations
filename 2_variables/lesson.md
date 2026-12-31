# Give a value a name with a variable

Suppose a program needs to remember how many minutes you studied so it can show that number later. A **variable** gives a value a name you can use in another instruction. Think of the name as a label that helps you find the value again.

## Read an assignment

**Assignment** connects a name to a value. Put the name on the left of `=` and the value on the right.

| Part | What it does |
| --- | --- |
| `minutes` | The variable name. It tells you what the number represents. When a name needs two words, you can join them with an underscore, as in `study_minutes`. |
| `=` | The assignment symbol. It tells Python to assign the value on the right to the name on the left. |
| `15` | The value on the right. Write a whole number like this using digits without quotation marks. |

```python
minutes = 15
```

Run this line by itself in a script and the terminal shows no program output. Python connects the name `minutes` to the value `15`. The assignment has done its job, and another line can now use the name to find that value.

## Display the value by name

In the first lesson, you put a string inside the parentheses of `print()`. You can also put a variable name there. Write the name without quotation marks so Python looks up its value and gives that value to `print()`.

Open [variables.py](variables.py). The line beginning with `#` is a **comment**, a note for the reader. Python skips the comment, assigns `15` to `minutes`, then looks up `minutes` and displays its value.

Before you run the file, say what each instruction does and predict the output.

```text
15
```

[Python documentation · Assignment](https://docs.python.org/3/reference/simple_stmts.html#assignment-statements) · [Python documentation · Names](https://docs.python.org/3/reference/lexical_analysis.html#identifiers)
