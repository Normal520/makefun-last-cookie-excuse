import os

LINE = "I ate the last Christmas cookie because my watch said I'd earned 412 calories, it was 411, so I'm still owed one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
