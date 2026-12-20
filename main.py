import os
# 美食汇 · 坏建议: the worst advice ever actually followed
# Revised: tighter setup, "real me" punchline lands the advice literally.
line = "'Just be yourself' — so I wore pajamas to the job interview, told the brutal truth, and security escorted the real me out."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
