# Python course instructions

## Read the overview first

Before planning, building, revising, or reviewing anything in this project, read [OVERVIEW.md](OVERVIEW.md) in full. Use it to guide the course scope, topic order, timing, and what learners should already know.

## Use both teaching sources

- Use the [official Python documentation](https://docs.python.org/3/) to teach Python. Consult the relevant sections for each topic and verify syntax, behavior, and expected results against them.
- Use the Python Starter Kit in Notion as the source of truth for how to word and explain concepts. Read the relevant pages and follow the guide’s terminology, tone, and plain-language explanations. Use the Python docs for technical accuracy and the Notion guide to decide how to explain the material to beginners. Keep direct links to the paid guide out of the project files.

## Organize lessons by topic

Give each topic its own folder. Use the existing folders, such as `1_print`, `2_variables`, and `3_data_types`. For new topics, follow the same `number_topic_name` pattern. The number follows the teaching order in `OVERVIEW.md`, and the name tells learners which concept the folder covers.

Include both files in each topic folder.

- **Python script (`.py`).** Provide a short, runnable example with descriptive names and a clear sequence. Add brief comments where a learner needs help understanding the purpose of a line or group of lines. Use the Markdown lesson for detailed explanations so the script stays easy to read.
- **Written lesson (`.md`).** Explain in plain language what the concept is, what problem it solves, and when to use it. Show a small example and break down its anatomy. Label each meaningful part, explain what it does, and describe what happens when Python runs the example. For `minutes = 15`, explain that `minutes` is the variable name, `=` assigns a value to that name, and `15` is the whole-number value. Connect the breakdown to the companion script so learners can recognize those parts in context.

## Teach with examples, then build one final project

Use examples from varied contexts in Think Like a Programmer and the other teaching blocks. Choose scenarios, sample data, and practice tasks that differ from the final project. Save the actual project scenario and its worked examples for the final project block.

Follow this sequence when creating, revising, or reviewing course material.

1. Introduce the concept in plain language. Explain the problem it solves and when to use it. Use a real-world analogy when it helps.
2. Use small, isolated instructor demonstrations in the topic lessons. Teach each new term, syntax form, function, and programming principle before using it. Give the expected result and explain how each example works.
3. Build the Weather Outfit Suggestion as the sole course project after all teaching blocks. Use concepts already covered and explain what each project line contributes.
4. Before finalizing, review each example and the final project line by line for untaught ideas. Add an earlier explanation or simplify the code where needed.
