# Place a value inside text with an f-string

If a program displays `15` by itself, the reader has to guess what it measures. An **f-string** lets you place a value inside text so the output can explain what the value means. Use one when a message depends on information stored in a variable.

## Read an f-string

Write `f` immediately before the opening quotation mark. Inside the string, put the variable name in **curly braces**, `{` and `}`. When Python creates the string, it looks up that name and puts the value in that spot. Everything else between the quotes appears as written.

```python
room = "B"
print(f"Room {room}")
```

| Part | What it does |
| --- | --- |
| `room = "B"` | Gives the text `"B"` the name `room`. |
| `f` | Goes before the opening quote and tells Python to fill in the braces. |
| `"Room {room}"` | The quotes mark the start and end of the string. The text `Room ` includes the space before the value. |
| `{room}` | Tells Python to look up `room` and place its value here. |
| `print()` | Displays the completed string. |

```text
Room B
```

## Code along with a timer label

Open [f_strings.py](f_strings.py). Give the timer length the name `minutes`. In the second line, the label `Minutes: ` stays as written, including its colon and space. The braces place the number from `minutes` into the string as text, then `print()` displays the message.

```python
minutes = 15
print(f"Minutes: {minutes}")
```

```text
Minutes: 15
```

Change the value to `20`, predict what the terminal will show, then run the file again. The output is `Minutes: 20` because the braces use the current value of `minutes`.

[Python documentation · Formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
