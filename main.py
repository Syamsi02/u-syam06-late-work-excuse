import os

ENTRY = "My dog hid my keys, my shoes, and my dignity \u2014 I found two of the three before I left."

assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
