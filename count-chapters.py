from pathlib import Path
import re

path = Path("procedure.md")  # 数えたいファイル名に書き換える
text = path.read_text(encoding="utf-8")

print("全体:", len(text), "字 /", len(text.splitlines()), "行")

# ## 見出しの位置で章に分ける（見出し行も章に含める）
starts = [m.start() for m in re.finditer(r"^## ", text, flags=re.M)]
bounds = [0] + starts + [len(text)]

total = 0
for i in range(len(bounds) - 1):
    chunk = text[bounds[i]:bounds[i + 1]]
    first_line = chunk.splitlines()[0] if chunk.splitlines() else "(空)"
    print(f"{first_line}: {len(chunk)}字")
    total += len(chunk)

print("章の合計:", total, "字")
print("全体と一致:", total == len(text))
