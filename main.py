import os

# The cat treats the household as a workplace and files notice.
line = (
    "Dear Human, I resign: you moved my sunbeam, rationed treats like "
    "a war economy, and still expect 6 a.m. yowling without overtime."
)

assert len(line.split()) <= 25, len(line.split())
assert 1 <= len(line) <= 200, len(line)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
