import os

# One line, 140 chars max: the most convincing lie a developer tells
# themselves right before shipping on Friday. Specific, self-deceptive,
# and instantly recognisable to anyone who has ever pushed the button.
# The lie works because every clause is true except the conclusion.
LINE = "It's a one-line fix, the tests are green, and I'll be checking Slack all weekend anyway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
