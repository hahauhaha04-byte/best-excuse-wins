import os

line = "I finished on time, then my cat walked across the keyboard, hit send on the wrong file, and now my boss thinks I'm fluent in gibberish."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
