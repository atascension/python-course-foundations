# Keep related values together in a list

## Definition

A **list** holds multiple values together in order. Each value in a list is called an **item**.

## Why It Exists

A program often needs to work with several related values in a specific order. A list stores them together and preserves that order. One name can refer to the whole group, so you can work with its items without managing a separate name for each one.

## Anatomy

Use **square brackets**, `[` and `]`, to mark where the list starts and ends. Put the items between the brackets and use a comma between neighboring items. Python keeps the items in the order you write them.

```python
route_stops = ["Library", "Park"]
print(route_stops)
```

| Part | What it does |
| --- | --- |
| `route_stops` | Names the entire list. |
| `=` | Assigns the list on the right to that name. |
| `[` and `]` | Enclose the items. |
| `"Library"` and `"Park"` | Are the first and second items. Each is a string. |
| `,` | Separates the items. |

`print()` looks up the list by name and displays it with its brackets. The quotes in the displayed list show which items are strings.

```text
['Library', 'Park']
```

## Practical Example

Open [session_lengths.py](session_lengths.py). Give the list the name `session_lengths`. Put the length of the first session inside the brackets, then a comma, then the length of the second session. Both items are whole numbers, so write them without quotation marks. In the last line, pass the name to `print()` to display the entire list.

```python
session_lengths = [15, 20]
print(session_lengths)
```

```text
[15, 20]
```

Predict what would change if you swapped the two numbers. Run it again to see `[20, 15]`. In the next lesson, Python will use this order to take one session length at a time.

## Common Use Cases

- Keep a playlist in the order you want the songs to play.
- Group several scores so you can work with them together.
- Keep the names of everyone signed up for a class under one name.

[Python documentation · Lists](https://docs.python.org/3/tutorial/introduction.html#lists)
