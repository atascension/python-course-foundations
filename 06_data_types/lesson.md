# Recognize four Python data types

## Definition

A **data type** tells Python what kind of value it is working with. Four common types are strings, integers, floats, and Booleans.

## Why It Exists

A program handles text, numbers, and true-or-false values in different ways. A value’s data type tells Python which operations it can perform and how those operations behave. Knowing the type helps you choose a value the program can use for the task.

## Anatomy

### Read one value of each type

| Python type | Use it for | How to read the example |
| --- | --- | --- |
| `str` (string) | Text such as a name or message | The matching quotes in `"Python practice"` mark the start and end of the text. |
| `int` (integer) | Whole numbers such as a count or whole minutes | `15` is written with digits and has no quotes or decimal point. |
| `float` | Numbers that can include a fractional part, such as measurements | The decimal point in `1.5` makes it a float. The value represents one and a half. |
| `bool` (Boolean) | A fact that can be true or false, such as whether a session is complete | `False` means the answer is no. Python's two Boolean values are `True` and `False`. Write them with a capital first letter and without quotes. |

Read each call on its own. `print()` displays the value it receives. For a string it displays the text inside the quotation marks.

| Call | Expected output |
| --- | --- |
| `print("Python practice")` | `Python practice` |
| `print(15)` | `15` |
| `print(1.5)` | `1.5` |
| `print(False)` | `False` |

### How Python knows the type

Python is **dynamically typed**. You can create a variable without **declaring** its type, which means writing a type for the variable ahead of time. As the program runs, Python uses the type of the value you assign. This is what **at runtime** means.

You can use `=` again with the same name to give it a new value. This is called **reassignment**. The new value can have a different type.

```python
minutes = 15
minutes = "15"
```

In the first line, `minutes` is the variable name, `=` assigns the value on the right to that name, and `15` is a whole number (`int`). The second line connects the same name to `"15"`, a string (`str`) because the digits are inside quotation marks. The terminal stays blank because both lines only assign values.

### Compare with Java

Java is **statically typed**. Each variable has a type that Java checks before the program runs. In this example, `int` before `minutes` declares it as a whole-number variable. The `=` sign assigns a value, and a semicolon ends each instruction.

```java
int minutes = 15;
minutes = "15";
```

The first line gives `minutes` a valid whole-number value. Java reports an error before the program runs because the second line tries to put text in an `int` variable.

## Practical Example

Open [data_types.py](data_types.py). In the first four instructions, `=` gives each value a name. Python uses the type of the value on the right of each `=`. `session_name` names the text, `minutes` names the whole number, `planned_hours` names the decimal number, and `session_complete` names the Boolean.

A blank line separates the two groups of instructions. The next four instructions use the same names in the same order. For each `print()` call, Python looks up the value for one name and displays it on its own line. Predict the four lines before you run the script.

```text
Python practice
15
1.5
False
```

## Common Use Cases

- Use a string for a name, label, or message.
- Use an integer for a count, such as the number of sessions attended.
- Use a float for a measurement that can have a fractional part, such as a distance of `2.5` miles.
- Use a Boolean for yes-or-no information, such as whether a task is complete.

[Python documentation · Numbers and text](https://docs.python.org/3/tutorial/introduction.html) · [Python documentation · Boolean type](https://docs.python.org/3/library/stdtypes.html#boolean-type-bool) · [Python documentation · Assignment](https://docs.python.org/3/reference/simple_stmts.html#assignment-statements) · [Java Language Specification · Types](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html)
