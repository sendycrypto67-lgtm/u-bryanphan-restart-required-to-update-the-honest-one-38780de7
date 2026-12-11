import os

LINE = "Restart required. I am a 2.4 GB update that fixes a typo in the calculator, and I am closing your 40 unsaved tabs and the 6,000-word report due in 9 minutes. [Restart now] [Restart now]"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
