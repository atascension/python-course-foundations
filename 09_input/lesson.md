# Read typed text and convert it to a number

## Definition

`input()` reads what a person types and gives it back as text. `int()` can turn text that represents a whole number into an integer.

## Why It Exists

A program needs a way to receive information from the person running it. `input()` lets them supply that information while the program runs without editing the code. The response comes back as text. `int()` converts whole-number text to a number the program can use in arithmetic.

## Anatomy

### Ask for text with `input()`

`input()` is a built-in function that waits for someone to type a line and press Enter. The string inside the parentheses is the **prompt**, the message that tells the person what to type. In this example, the prompt ends with a space so there is a gap before the response.

```python
name = input("Enter your name: ")
print(name)
```

The first line shows the prompt and waits. When you type `Sam` and press Enter, `input()` **returns** `"Sam"`, which means it gives that text back to the line that called it. The `=` assigns the returned text to `name`. The next line displays the stored name.

```text
Enter your name: Sam
Sam
```

The `Sam` on the first line is what you type. The second line is what `print()` displays. If you type digits instead, `input()` still returns a string. Typing `10` gives Python the text `"10"`.

### Turn whole-number text into an integer

An **integer** is a whole number. Give `int()` a string that represents a whole number, and it gives back that number. Changing the kind of value this way is called **type conversion**.

```python
points_text = "12"
points = int(points_text)
print(points)
```

`points_text` holds a string because `"12"` has quotes. In the second line, `int` names the conversion and the parentheses hold the value to convert. Python looks up `points_text`, converts `"12"` to the integer `12`, and assigns that result to `points`. The text is still available under `points_text`.

```text
12
```

## Practical Example

Open [user_input.py](user_input.py). The first line asks for the starting points and stores the response as text. The next assignment converts that text and gives the number a separate name. Add five bonus points to the number, then display the new total.

```python
starting_points_text = input("Enter starting points: ")
starting_points = int(starting_points_text)
total_points = starting_points + 5
print(total_points)
```

Run the file. At the prompt, type `10` and press Enter. Python converts `"10"` to `10`. The addition gives `15`, which appears on the second line.

```text
Enter starting points: 10
15
```

Use whole numbers for this demonstration. Try `20` on a second run and look for `25`.

## Common Use Cases

- Ask someone for their name to use in a greeting. Keep the response as text.
- Ask for a whole-number quantity, then convert it before using it to calculate a price.
- Ask for a score, then convert it before comparing it with a numeric goal.

[Python documentation · `input()`](https://docs.python.org/3/library/functions.html#input) · [Python documentation · `int()`](https://docs.python.org/3/library/functions.html#int)
