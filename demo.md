# Markdown to Excel Converter - Demo Guide

このドキュメントは、Markdown to Excel Converterのデモ手順と結果をまとめたものです。

## デモの目的

このデモでは、以下のことを示します：
1. MarkdownファイルからExcelファイルへの変換プロセス
2. 複数のH1見出しが別々のシートに分割される様子
3. データ型の自動推論機能
4. 生成されたExcelファイルの見た目と機能

## デモ手順

### ステップ1: サンプルMarkdownファイルの準備

```bash
# プロジェクトディレクトリに移動
cd Markdown-to-Excel

# サンプルファイルを確認
cat fixtures/sample.md
```

### ステップ2: 変換の実行

```bash
# 基本的な変換
python src/main.py fixtures/sample.md -o output/demo_output.xlsx

# スタイルを指定した変換
python src/main.py fixtures/sample.md -o output/demo_standard.xlsx --style standard
python src/main.py fixtures/sample.md -o output/demo_table_heavy.xlsx --style table_heavy
```

### ステップ3: 結果の確認

1. `output/demo_output.xlsx` をExcelで開く
2. シート名を確認（H1見出しから生成された名前）
3. テーブルのフォーマットを確認
4. データ型が正しく推論されているか確認

## 期待される結果

### 入力（Markdown）

```markdown
# サンプルデータ

## データテーブル

| 名前 | 年齢 | 都市 |
|------|------|------|
| 山田太郎 | 30 | 東京 |
| 佐藤花子 | 25 | 大阪 |
```

### 出力（Excel）

- **シート名**: `サンプルデータ` (H1見出しから生成)
- **列名**: `名前`, `年齢`, `都市`
- **データ型**:
  - `名前`: 文字列
  - `年齢`: 数値（整数）
  - `都市`: 文字列
- **フォーマット**:
  - ヘッダー行: 太字、背景色付き
  - テーブルスタイル: 標準テーブルスタイル
  - ヘッダー行固定

## 複数シートのデモ

### 入力（Markdown）

```markdown
# 2024年1月データ

| 項目 | 値 |
|------|-----|
| 売上 | 100万円 |

# 2024年2月データ

| 項目 | 値 |
|------|-----|
| 売上 | 120万円 |
```

### 出力（Excel）

- **シート1**: `2024年1月データ`
- **シート2**: `2024年2月データ`

各シートに独立したテーブルが配置されます。

## 実用例のデモ

### データ分析用途

```bash
python src/main.py fixtures/example_data_analysis.md -o output/data_analysis.xlsx --style standard
```

**結果**: 調査結果がExcel形式で出力され、ピボットテーブルやグラフ作成に使用可能

### チームレポート用途

```bash
python src/main.py fixtures/example_team_report.md -o output/team_report.xlsx --style table_heavy
```

**結果**: プロジェクト進捗が複数シートに整理され、強調されたテーブルヘッダーで可読性向上

### CI/CD自動化用途

```bash
python src/main.py fixtures/example_ci_automation.md -o output/ci_report.xlsx --style spec --locale en-US
```

**結果**: ビルドレポートが仕様準拠のフォーマットで出力され、自動配布に適した形式

## トラブルシューティング

### エラー: "ModuleNotFoundError"

```bash
pip install -r requirements.txt
```

### エラー: "File not found"

入力ファイルのパスを確認してください。

### エラー: "Permission denied"

出力先ディレクトリの書き込み権限を確認してください。

## 次のステップ

1. 独自のMarkdownファイルで試す
2. 複数のスタイルを比較する
3. CI/CDパイプラインに統合する
4. カスタムフォーマットを追加する（開発者向け）
