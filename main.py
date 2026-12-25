import os

LINE = "I missed the train because my cat sat on my shoes, baked them warm, and stared until apologizing to her felt more urgent than apologizing to you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
