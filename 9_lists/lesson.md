# Keep related values together in a list

A **list** holds multiple values together in order. Use one when several values belong to the same group, such as the stops on a route or the lengths of practice sessions. You can give the entire group one name. Each value in the list is called an **item**.

## Read a list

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

## Code along with session lengths

Open [session_lengths.py](session_lengths.py). Give the list the name `session_lengths`. Put the length of the first session inside the brackets, then a comma, then the length of the second session. Both items are whole numbers, so write them without quotation marks. In the last line, pass the name to `print()` to display the entire list.

```python
session_lengths = [15, 20]
print(session_lengths)
```

```text
[15, 20]
```

Predict what would change if you swapped the two numbers. Run it again to see `[20, 15]`. In the next lesson, Python will use this order to take one session length at a time.

[Python documentation · Lists](https://docs.python.org/3/tutorial/introduction.html#lists)
