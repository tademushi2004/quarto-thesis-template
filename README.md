# Quarto 卒業研究テンプレート

進捗報告書、発表スライド、卒論概要、卒業論文を、1 つのリポジトリから Quarto で作るためのテンプレートです。

> サンプルの本文・数値・氏名はすべて架空です。自分の研究に合わせて書き換えて使ってください。
> 書式は一例です。大学・研究室の決まりがある場合は、そちらを優先してください。

## 必要なもの

- [Quarto](https://quarto.org/)（PDF を作るには `quarto install tinytex` で LaTeX も入れる）
- Git
- Python 3（図を作るスクリプトを動かす場合。`pip install matplotlib`）
- VS Code（中身を見る・書くため。Quarto 拡張機能があると便利）

## フォルダ構成

```text
├─ _quarto.yml            # 共通設定（どのファイルを出力対象にするか）
├─ references.bib         # 文献は全提出物で共通の 1 ファイル
├─ styles/                # 見た目の設定（報告書・スライド・概要）と文献の書式（CSL）
├─ templates/             # 新しい提出物のひな形
├─ tools/
│   └─ new_submission.ps1 # ひな形から提出物を作るスクリプト（Windows の PowerShell 用）
├─ data/                  # 実験データ（サンプルは架空のデータ）
├─ submissions/           # 提出物（日付_種類のフォルダ）
│   ├─ 2026-10-23_gaiyo/  # 卒論概要（A4・1 ページ・2 段組）
│   ├─ 2026-11-12_report/ # 進捗報告書（PDF）
│   └─ 2026-11-19_slides/ # 進捗発表スライド（reveal.js の HTML）
└─ thesis/                # 卒業論文（章ごとに chapters/ に分ける）
```

## 使い方

### 1. 自分用に書き換える

- `templates/report.qmd`、`templates/slides.qmd` の氏名
- `tools/new_submission.ps1` の `$Prefix`（ファイル名の先頭）
- `thesis/sotsuron.qmd` の題目・氏名・提出日、`thesis/sotsuron-header.tex` の所属・学生 ID・指導教員
- `styles/*.yml` と `styles/*-header.tex` の書式（研究室の指定に合わせる）

### 2. 提出物を作る

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\new_submission.ps1 -Type report -Date 2026-11-26
```

`submissions/2026-11-26_report/yourname_20261126_Report.qmd` ができるので、中身を書きます。

### 3. PDF やスライドを出す

```text
quarto render submissions/2026-11-26_report/yourname_20261126_Report.qmd
quarto render thesis/sotsuron.qmd
```

`quarto render` だけを実行すると、`submissions/` と `thesis/` の全文書を作り直します。

### 4. 図を作る

図はスクリプトから作ります。リポジトリの直下で実行します。

```text
python submissions/2026-11-12_report/make_figures.py
```

### 5. 提出した時点を残す

```text
git tag submit/2026-11-26_report
git push --tags
```

## 運用のルール

- 見た目の設定は `styles/` に置き、各文書が `metadata-files` で読み込みます。`_quarto.yml` には書きません。
- 昔の提出物の見た目を変えたくないときは、新しい設定ファイルを作り、新しい提出物だけそちらを読み込みます。
- PDF と HTML は Git に入れません（`.qmd` からいつでも作り直せるため）。
- 卒論の表紙・要旨は `thesis/thesis-style.sty` で作っています。大学・研究室のスタイルファイルがある場合は差し替えてください。
- 卒論概要は、UD デジタル教科書体（Windows に標準で入っている）があればそれを使い、無ければ既定のフォントで組みます。

## ライセンス

MIT License（`LICENSE` を参照）。CSL ファイルとフォントは、それぞれ元のライセンスに従います。
