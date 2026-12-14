"""
make_fonts.py — スライド用フォント（Noto Sans CJK JP の部分集合）を作る

使い方（Noto Sans CJK の .ttc がある環境で）：
    pip install fonttools
    python styles/fonts/make_fonts.py <NotoSansCJK のフォルダ>
JIS 第1・第2水準漢字、かな、英数記号、全角記号に加え、submissions/ 以下の qmd に現れる文字をすべて含める。
"""

import glob
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RANGES = [(0x20, 0x7F), (0xA0, 0x100), (0x2000, 0x2070), (0x2190, 0x21FF), (0x2200, 0x22FF),
          (0x2460, 0x2474), (0x25A0, 0x2600), (0x3000, 0x3100), (0xFF00, 0xFFEF), (0x0391, 0x03CA)]


def codepoints():
    cps = {c for a, b in RANGES for c in range(a, b)}
    for c in range(0x4E00, 0xA000):           # JIS X 0208 の漢字
        try:
            chr(c).encode("shift_jis")
            cps.add(c)
        except UnicodeEncodeError:
            pass
    for f in glob.glob(str(REPO / "submissions" / "**" / "*.qmd"), recursive=True):
        cps |= {ord(ch) for ch in Path(f).read_text(encoding="utf-8") if ord(ch) >= 0x20}
    return sorted(cps)


def main(src_dir):
    uni = HERE / "_unicodes.txt"
    uni.write_text("\n".join(f"U+{c:04X}" for c in codepoints()), encoding="utf-8")
    for w in ["Regular", "Bold"]:
        subprocess.run(["pyftsubset", str(Path(src_dir) / f"NotoSansCJK-{w}.ttc"), "--font-number=0",
                        f"--unicodes-file={uni}", "--flavor=woff", "--name-IDs=*",
                        f"--output-file={HERE / f'NotoSansJP-{w}.woff'}"], check=True)
    uni.unlink()


if __name__ == "__main__":
    main(sys.argv[1])
