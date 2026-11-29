"""skills/ と templates/ を結合して、ChatGPT に上げる1ファイルを作る。

使い方: python tools/build_chatgpt_file.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    "skills/01-sozai-shuyaku/SKILL.md",
    "skills/02-profile/SKILL.md",
    "skills/03-kigyo-research/SKILL.md",
    "skills/04-kigyo-hyoka/SKILL.md",
    "skills/04-kigyo-hyoka/references/業界の見る所.md",
    "skills/05-es-chushaku/SKILL.md",
    "templates/profile.md",
]
OUT = ROOT / "chatgpt/上げるファイル/就活ES支援_手順書_全工程.md"

parts = [
    "# 就活ES支援 手順書（全工程）\n\n"
    "このファイルは、工程1〜5の手順と、業界の見る所・プロフィールの型をまとめたもの。"
    "指示文から参照される。\n"
]
for f in FILES:
    text = (ROOT / f).read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    parts.append(f"\n---\n<!-- 元: {f} -->\n{text.strip()}\n")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("".join(parts), encoding="utf-8")
print(f"wrote {OUT.relative_to(ROOT)} ({len(''.join(parts))} chars)")
