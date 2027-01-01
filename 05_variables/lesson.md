# Give a value a name with a variable

## Definition

A **variable** is a name that refers to a value. Think of the name as a label that helps you find the value again.

## Why It Exists

Writing the same value in several places makes it harder to update. A variable gives the value one name so several instructions can use it. You can change the assigned value in one place, and a descriptive name helps the reader understand what it represents.

## Anatomy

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

In Hello World, you put a string inside the parentheses of `print()`. You can also put a variable name there. After the assignment above, `print(minutes)` displays `15`. Write the name without quotation marks so Python looks up its value and gives that value to `print()`.

## Practical Example

Open [variables.py](variables.py). The line beginning with `#` is a **comment**, a note for the reader. Python skips the comment, assigns `15` to `minutes`, then looks up `minutes` and displays its value.

```python
# Give the study time a name so we can use it again.
minutes = 15
print(minutes)
```

Before you run the file, say what each instruction does and predict the output.

```text
15
```

## Common Use Cases

- Name a value you use more than once, such as the length of a lesson.
- Save a calculation’s result to display or use in another calculation.
- Give a changeable setting a clear name, such as the number of bonus points in a game.

[Python documentation · Assignment](https://docs.python.org/3/reference/simple_stmts.html#assignment-statements) · [Python documentation · Names](https://docs.python.org/3/reference/lexical_analysis.html#identifiers)
