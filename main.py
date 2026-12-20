import os
# 美食汇 · 坏建议: the worst advice ever actually followed
line = "'Just be yourself' — so I showed up to the job interview in pajamas, told the truth, and got escorted out as myself."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
