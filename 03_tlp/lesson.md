# Think Like a Programmer

## Definition

Thinking like a programmer means deciding what problem you’re trying to solve and working out the steps in plain English before you write code.

## Why It Exists

Knowing what individual lines of code do is only part of writing a program. You also need to decide what the program should accomplish, what information it needs, and what order the steps go in. A plain-English plan makes those decisions clear and gives you a way to choose which Python concepts fit each step.

## Anatomy

### 1. Identify the problem

Decide who the program is for and what you want it to do for them. Start with these questions.

- Who needs help, and what are they trying to do?
- What’s getting in their way?
- What information do I have, and what do I still need to find out?
- What rules or limits does the program need to follow?
- What result should the person get?
- How will I know whether the program solved the problem?

Put the goal, the information you’ll need, and the result you expect into a sentence or two. That gives you something to check when you run the program.

For example, a class organizer needs to know whether ten attendees will fit in a room with eight chairs. The expected answer is that there aren’t enough chairs. Those two counts give you a test case for the program later.

### 2. Break the problem into smaller tasks

Now work out how to get from the information you have to the result you want. **Pseudocode** is a plan that describes what a program should do, step by step. Write each action in plain English on its own line, then put the lines in the order they need to happen. Read the plan from top to bottom to check for missing steps before you write any Python. If a task still feels too big to explain clearly, split it into smaller actions until you can say what happens in each one.

When you write your own pseudocode, ask yourself these questions.

- What has to happen first to get the result I want?
- What information does each task need, and where will it come from?
- Which task still has several actions I could write down separately?

### 3. Choose the concepts that fit

A **programming concept** is an idea you can use to tell a computer what to do. Read each task and ask which idea in Python would help you carry it out. Say how the idea helps with that particular task. If you’re unsure what to use, ask how to do that one task in Python.

- What do I need Python to do for this task?
- Which tasks on my list can I complete with the Python concepts I already know?
- If I’m stuck on a task, is there a Python concept I haven’t learned yet that I could look up?

### 4. Turn the plan into code

**Code** is the set of instructions you write in a programming language. Keep your plain-English plan beside you and translate one task at a time into Python. When you run the program, compare what it does with the result you described in step 1. If the result is different, walk through your tasks again to see where the program went off track.

- Which task am I turning into code now?
- What should happen when I run what I’ve written so far?
- If I get a different result, what’s the first task I should check?

## Practical Example

Someone is buying several tickets at the same price and wants to know the total cost. The program needs the number of tickets and the price of one ticket. It should show the total.

```text
Ask how many tickets the person wants.
Ask how much one ticket costs.
Multiply the number of tickets by the price of one ticket.
Show the total cost.
```

The first two lines gather the information the program needs. The third calculates the total, and the last shows it to the person. If they want 3 tickets at $8 each, the total should be **$24**.

Read the plan one line at a time. The first two steps need a way to ask for and remember a number. The third needs multiplication. The last needs a way to display the result. As you learn those Python tools, you can turn each step into code and test it against the $24 you worked out by hand.

### Work backward with AI

Copy this prompt into an AI assistant and replace the last line with what you were given. If you’re looking at a program you can try, describe what it does.

```text
I’m learning Python. Help me work backward from the material below to figure
out what problem it’s meant to solve. Use plain English.

Tell me what you think someone is trying to accomplish and point to the details
that support your answer. Say what you’re assuming. If something important is
unclear, ask me one question at a time. If I can’t answer, leave that detail open.

When we have enough information, help me write the problem in one or two
sentences. Include who needs help, what they’re trying to do, what information
the program can use, and what result the person should get. Note any rules we
need to follow. Stop there so I can plan how to solve it.

[Paste what you were given, or describe what you observed.]
```

## Common Use Cases

- Plan a program from a short description, such as a tool that totals a shopping list.
- Break down a manual task, such as counting responses on a sign-up sheet, before automating it.
- Trace the steps in a program when its result differs from the answer you expected.
