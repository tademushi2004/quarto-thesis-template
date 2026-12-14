"""
make_figures.py — 卒論概要の図を作る（サンプル）

使い方（リポジトリ直下で）：
    python submissions/2026-10-23_gaiyo/make_figures.py
入力：data/results.csv（架空の実験結果）
出力：submissions/2026-10-23_gaiyo/images/fig_success.png
  2 段組の 1 段の幅（約 78mm）に収まる大きさで描く。
"""

import csv
import logging
from pathlib import Path

import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA = REPO_ROOT / "data" / "results.csv"
OUT = Path(__file__).resolve().parent / "images"

METHODS = [("random", "ランダム歩行"), ("right_hand", "右手法"), ("bfs", "幅優先探索")]
LIMIT = 100  # この歩数以内にゴールできたら成功


def main():
    # 入っている日本語フォントを上から順に使う（見つからない名前の警告は出さない）
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    plt.rcParams["font.family"] = ["Yu Gothic", "Meiryo", "Noto Sans CJK JP", "IPAexGothic", "sans-serif"]
    plt.rcParams.update({"font.size": 7})
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
    rates = []
    for key, _ in METHODS:
        steps = [r["steps"] for r in rows if r["method"] == key]
        rates.append(sum(1 for s in steps if s and int(s) <= LIMIT) / len(steps))

    fig, ax = plt.subplots(figsize=(3.1, 1.6))
    bars = ax.bar([label for _, label in METHODS], rates, color=["#9e9e9e", "#64b5f6", "#1565c0"], width=0.6)
    for b, r in zip(bars, rates):
        ax.text(b.get_x() + b.get_width() / 2, r + 0.02, f"{r:.0%}", ha="center", va="bottom")
    ax.set_ylim(0, 1.1)
    ax.set_ylabel(f"成功率（{LIMIT}歩以内）")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "fig_success.png", dpi=400)
    plt.close(fig)


if __name__ == "__main__":
    main()
