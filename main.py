import os

line = "★★☆☆☆ Third time this week they boiled me at 2:17 a.m. in the mug they never wash, ate me over a deadline due at nine, and called it dinner — I expire in 2027; their sleep schedule already has."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
