import os

TEXT = (
    "Auto-reply: my human is on vacation. I now run the inbox; "
    "emergencies will be sat on until they become less urgent."
)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
