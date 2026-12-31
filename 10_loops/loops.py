# Add each session to a running total.
session_lengths = [15, 20]
total_minutes = 0
for session_minutes in session_lengths:
    total_minutes = total_minutes + session_minutes
print(total_minutes)

# Increase the counter so the condition eventually becomes false.
counter = 0
while counter < 2:
    print(counter)
    counter = counter + 1
