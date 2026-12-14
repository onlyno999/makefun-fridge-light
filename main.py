import os

# Revised: leftover named, excuse quoted, blame assigned, last-clause turn.
text = (
    "3 a.m. and you're eating your sister's tiramisu 'just to check it's still good' — "
    "blame the cat at breakfast; I saw it all, and I only glow for the guilty."
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
