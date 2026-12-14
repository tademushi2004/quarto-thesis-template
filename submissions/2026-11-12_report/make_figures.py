"""
make_figures.py — 進捗報告書の図を作る（サンプル）

使い方（リポジトリ直下で）：
    python submissions/2026-11-12_report/make_figures.py
入力：data/results.csv（架空の実験結果）
出力：submissions/2026-11-12_report/images/fig_curve.png
"""

import csv
import logging
from pathlib import Path

import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA = REPO_ROOT / "data" / "results.csv"
OUT = Path(__file__).resolve().parent / "images"

METHODS = [("random", "ランダム歩行", "#9e9e9e"), ("right_hand", "右手法", "#64b5f6"), ("bfs", "幅優先探索", "#1565c0")]
T_MAX = 150


def main():
    # 入っている日本語フォントを上から順に使う（見つからない名前の警告は出さない）
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    plt.rcParams["font.family"] = ["Yu Gothic", "Meiryo", "Noto Sans CJK JP", "IPAexGothic", "sans-serif"]
    plt.rcParams.update({"font.size": 10})
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))

    fig, ax = plt.subplots(figsize=(6.0, 3.0))
    for key, label, color in METHODS:
        steps = [int(r["steps"]) if r["steps"] else 10**9 for r in rows if r["method"] == key]
        t = list(range(T_MAX + 1))
        ax.plot(t, [sum(s <= x for s in steps) / len(steps) for x in t], color=color, lw=2, label=label)
    ax.set_xlim(0, T_MAX)
    ax.set_ylim(0, 1.0)
    ax.set_xlabel("歩数")
    ax.set_ylabel("ゴールした割合")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "fig_curve.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
