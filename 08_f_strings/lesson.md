# Place a value inside text with an f-string

## Definition

An **f-string**, short for **formatted string**, lets you place a value inside a piece of text.

## Why It Exists

A message often needs both fixed wording and values that change while the program runs. An f-string lets you write the wording once and mark where the values belong. Python fills in those spots when it builds the message, so the reader can see what each value means.

## Anatomy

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

## Practical Example

Open [f_strings.py](f_strings.py). Give the timer length the name `minutes`. In the second line, the label `Minutes: ` stays as written, including its colon and space. The braces place the number from `minutes` into the string as text, then `print()` displays the message.

```python
minutes = 15
print(f"Minutes: {minutes}")
```

```text
Minutes: 15
```

Change the value to `20`, predict what the terminal will show, then run the file again. The output is `Minutes: 20` because the braces use the current value of `minutes`.

## Common Use Cases

- Label a measurement or total so the reader knows what the number means.
- Include a person’s name in a greeting.
- Put a changing value, such as the number of seats left, into a status message.

[Python documentation · Formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
