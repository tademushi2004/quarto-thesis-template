"""
slides_to_pdf.py — Quarto（revealjs）のスライドを、コマンド 1 つで PDF にする

準備（最初の 1 回だけ）：
    pip install playwright
    （Edge も Chrome も入っていない PC では、python -m playwright install chromium も実行する）
使い方（リポジトリ直下で実行）：
    python tools/slides_to_pdf.py submissions/2026-11-19_slides/yourname_20261119_Presentation.qmd
        → quarto render で HTML を作り、PDF にする。途中でできた HTML は消す（前からあった HTML は残す）
    python tools/slides_to_pdf.py ….qmd --keep-html     # HTML も残す（ブラウザで発表するとき）
    python tools/slides_to_pdf.py ….html                # すでにある HTML を PDF にするだけ
出力：元のファイルと同じ場所に、同じ名前の .pdf（同じ名前の PDF は上書きする）
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

# 画像・フォント・数式（MathJax 2）の表示がすべて終わるまで待つ
WAIT_JS = """async () => {
  await document.fonts.ready;
  await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
  if (window.MathJax && MathJax.Hub) await new Promise(r => MathJax.Hub.Queue(r));
}"""
BROKEN_JS = "() => [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src') || i.dataset.src)"

# 紙面の下や右にはみ出した文字・画像があるページの番号を返す
OVERFLOW_JS = """() => [...document.querySelectorAll('.pdf-page')].flatMap((pg, i) => {
  const b = pg.getBoundingClientRect();
  const out = [...pg.querySelectorAll('p, li, td, img, h2, .csl-entry')].filter(e => !e.closest('aside')).some(e => {
    const r = e.getBoundingClientRect();
    return r.height && (r.bottom > b.bottom + 1 || r.right > b.right + 1);
  });
  return out ? [i + 1] : [];
})"""


def render_html(qmd):
    quarto = shutil.which("quarto")
    if quarto is None:
        sys.exit("quarto が見つかりません")
    subprocess.run([quarto, "render", str(qmd)], check=True)
    return qmd.with_suffix(".html")


def launch(p):
    """Windows に入っている Edge、Chrome の順に試し、なければ Playwright の Chromium を使う。"""
    for channel in ("msedge", "chrome", None):
        try:
            return p.chromium.launch(channel=channel)
        except Exception:
            continue
    sys.exit("ブラウザが見つかりません。python -m playwright install chromium を実行してください")


def html_to_pdf(html, pdf):
    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page()
        page.goto(html.as_uri() + "?print-pdf")                  # reveal.js の印刷用の表示
        page.wait_for_selector(".pdf-page", state="attached")    # 1 枚 1 ページに分かれるのを待つ
        page.evaluate(WAIT_JS)
        page.wait_for_timeout(1000)
        slides = page.locator(".pdf-page").count()
        for src in page.evaluate(BROKEN_JS):
            print(f"注意：画像を読み込めませんでした：{src}")
        for n in page.evaluate(OVERFLOW_JS):
            print(f"注意：{n} ページ目の内容が、紙面からはみ出しています")
        page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        browser.close()
    print(f"{pdf}（{slides} ページ）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", type=Path)
    ap.add_argument("--keep-html", action="store_true")
    args = ap.parse_args()
    src = args.file.resolve()
    html, files = src.with_suffix(".html"), src.with_name(src.stem + "_files")
    had_html = html.exists()

    if src.suffix == ".qmd":
        render_html(src)
    html_to_pdf(html, src.with_suffix(".pdf"))

    if src.suffix == ".qmd" and not (args.keep_html or had_html):
        html.unlink()
        shutil.rmtree(files, ignore_errors=True)


if __name__ == "__main__":
    main()
