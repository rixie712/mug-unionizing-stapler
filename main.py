import os

# Three in the afternoon, and the mug has had enough. Empty,
# cold, and now organising with the stapler until somebody
# walks the six steps to the coffee pot.
LINE = "3pm. Empty, cold, and unionizing with the stapler. Our one demand: coffee."

# A text message is one breath: collapse any stray whitespace
# an edit might leave behind.
LINE = " ".join(LINE.split())

# The brief asks for under 159 characters.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) < 159, len(LINE)

assert LINE.endswith("."), "text ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
