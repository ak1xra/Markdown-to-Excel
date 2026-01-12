# Markdown to Excel Converter

MarkdownファイルをExcel形式（.xlsx）に変換するツールです。意味構造を100%保持したまま、決定論的・再現可能な変換を実現します。

> 📸 **デモ**: 変換の様子を確認したい方は [`demo.md`](demo.md) を参照してください。

## 📋 このツールについて

このツールは、Markdown形式で書かれたファイルを、Excelで開いて使える形式（.xlsxファイル）に変換します。

### できること

- ✅ MarkdownのテーブルをExcelシートに変換
- ✅ 複数の見出し（H1）を別々のシートに分割
- ✅ データ型を自動で判別（数字、文字、日付など）
- ✅ 意味構造をそのまま保持

### 主な用途

- Markdownで管理しているデータをExcelで分析したい
- チーム内でExcelファイルとして共有したい
- 自動化システムで変換処理を行いたい

---

## 🚀 簡単な使い方（3ステップ）

### ステップ1: インストール

まず、Pythonがインストールされていることを確認してください。

**Pythonの確認方法：**
- Windows: コマンドプロンプトで `python --version` と入力
- Mac/Linux: ターミナルで `python3 --version` と入力

バージョンが表示されればOKです。表示されない場合は、[Python公式サイト](https://www.python.org/downloads/)からインストールしてください。

**必要なライブラリのインストール：**

プロジェクトフォルダに移動して、以下のコマンドを実行してください：

```bash
cd Markdown-to-Excel
pip install -r requirements.txt
```

または

```bash
pip3 install -r requirements.txt
```

### ステップ2: Markdownファイルの準備

変換したいMarkdownファイル（.mdファイル）を用意してください。

**例：`sample.md`**
```markdown
# サンプルデータ

## データテーブル

| 名前 | 年齢 | 都市 |
|------|------|------|
| 山田太郎 | 30 | 東京 |
| 佐藤花子 | 25 | 大阪 |
```

### ステップ3: 変換実行

コマンドを実行して変換します：

```bash
python src/main.py sample.md -o output.xlsx
```

これで、`output.xlsx`というExcelファイルが作成されます。

---

## 📖 詳しい使い方

### 基本的な使い方

```bash
python src/main.py <入力ファイル> -o <出力ファイル>
```

**例：**
```bash
# 入力ファイル: input.md → 出力ファイル: output.xlsx
python src/main.py input.md -o output.xlsx

# 出力ファイル名を指定しない場合（自動で入力ファイル名.xlsxになる）
python src/main.py input.md
```

### オプション

#### `-o, --output`：出力ファイル名を指定

```bash
python src/main.py input.md -o result.xlsx
```

#### `--style`：Excelスタイルを指定

- `standard`（デフォルト）: 標準スタイル
- `spec`: 仕様書スタイル
- `table_heavy`: テーブル重視スタイル

```bash
python src/main.py input.md --style spec
```

#### `--locale`：ロケールを指定

- `ja-JP`（デフォルト）: 日本語
- `en-US`: 英語

```bash
python src/main.py input.md --locale en-US
```

---

## 📝 Markdown → Excel 変換ルール

このツールは、以下のルールに従って変換します：

| Markdown要素 | Excelでの表示 |
|:------------|:-------------|
| `# H1` 見出し | 新しいシート（Sheet）に分割 |
| `## H2` 見出し | セクションヘッダ行として表示 |
| テーブル `\| 列1 \| 列2 \|` | Excelテーブルとしてそのまま表示 |
| リスト `- 項目` | 縦方向のセルとして表示 |
| コードブロック | 別シートまたはコメントとして表示 |
| **太字** | 太字フォントで表示 |
| `インラインコード` | 等幅フォントで表示 |

---

## 💡 使用例

### 例1: 基本的な変換

**入力ファイル（data.md）：**
```markdown
# 顧客データ

| 顧客ID | 名前 | メール |
|--------|------|--------|
| 001 | 山田太郎 | yamada@example.com |
| 002 | 佐藤花子 | sato@example.com |
```

**コマンド：**
```bash
python src/main.py data.md -o customers.xlsx
```

**結果：**
- `customers.xlsx`が作成される
- 「顧客データ」というシートにテーブルが配置される

### 例2: 複数シートに分割

**入力ファイル（report.md）：**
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

**コマンド：**
```bash
python src/main.py report.md
```

**結果：**
- 2つのシートが作成される
  - 「2024年1月データ」シート
  - 「2024年2月データ」シート

---

## ❓ よくある質問（FAQ）

### Q1: Pythonのバージョンは何が必要ですか？

A: Python 3.8以上が必要です。最新版の使用を推奨します。

### Q2: エラーが出た場合はどうすればいいですか？

A: エラーメッセージを確認してください。よくあるエラー：

- **「コマンドが見つかりません」**: Pythonが正しくインストールされていない可能性があります
- **「ファイルが見つかりません」**: 入力ファイルのパスが正しいか確認してください
- **「モジュールが見つかりません」**: `pip install -r requirements.txt`を実行してください

### Q3: 大きなファイルも変換できますか？

A: はい、変換可能です。ただし、ファイルサイズが大きいほど処理時間がかかります。

- 小規模ファイル（<1MB）: 数秒
- 中規模ファイル（1-10MB）: 30秒程度
- 大規模ファイル（>10MB）: 2分程度

### Q4: 画像やリンクは変換されますか？

A: 現在はテキストとテーブルに焦点を当てています。画像埋め込みは今後の対応予定です。

### Q5: CSV形式で出力できますか？

A: 現在はExcel形式（.xlsx）のみ対応しています。CSV出力は今後の対応予定です。

---

## 🔧 トラブルシューティング

### インストールでエラーが出る場合

```bash
# Pythonのバージョン確認
python --version

# pipのアップグレード
pip install --upgrade pip

# 個別にインストール
pip install markdown-it-py pandas openpyxl pydantic
```

### 実行時にエラーが出る場合

1. 入力ファイルが正しく存在するか確認
2. ファイルの文字エンコーディングがUTF-8か確認
3. ファイルに書き込み権限があるか確認

---

## 🧪 テスト

テストを実行するには：

```bash
pytest tests/
```

---

## 📚 実用例

### データ分析用途

調査結果や研究データをMarkdownからExcelに変換し、統計分析やグラフ作成に活用します。

**サンプルファイル**: `fixtures/example_data_analysis.md`

```bash
python src/main.py fixtures/example_data_analysis.md -o output/data_analysis.xlsx --style standard
```

詳細は [`docs/examples/example1_data_analysis.md`](docs/examples/example1_data_analysis.md) を参照してください。

---

### チームレポート用途

プロジェクト進捗レポートやステータス更新をMarkdownからExcelに変換し、チームメンバーや経営層と共有します。

**サンプルファイル**: `fixtures/example_team_report.md`

```bash
python src/main.py fixtures/example_team_report.md -o output/team_report.xlsx --style table_heavy
```

詳細は [`docs/examples/example2_team_report.md`](docs/examples/example2_team_report.md) を参照してください。

---

### CI/CD自動化用途

CI/CDパイプラインでビルドレポートやテスト結果をMarkdownからExcelに自動変換し、リリースノートに添付したり、メールで送信します。

**サンプルファイル**: `fixtures/example_ci_automation.md`

```bash
python src/main.py fixtures/example_ci_automation.md -o output/ci_report.xlsx --style spec --locale en-US
```

詳細は [`docs/examples/example3_ci_automation.md`](docs/examples/example3_ci_automation.md) を参照してください。

---

## 📚 技術情報

### システム要件

- Python 3.8+
- 必要なライブラリ（requirements.txt参照）

### 主要なライブラリ

- `markdown-it-py`: Markdownパース
- `pandas`: データ構造操作
- `openpyxl`: Excel生成
- `pydantic`: データモデル検証

### アーキテクチャ

6つのエージェントによるパイプライン構成：

```
Markdown → Parser → Semantic Resolver → Table Normalizer 
→ Schema Designer → Formatter → Validator → Excel
```

---

## 📄 ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は [LICENSE](LICENSE) ファイルを参照してください。

---

## 🤝 貢献

バグ報告や機能改善のプルリクエストを歓迎します。詳細は `CONTRIBUTING.md` を参照してください（現在作成中）。

---

## 📞 サポート

問題が発生した場合は、GitHubのIssuesで報告してください。

---

**言語:** [日本語 (Japanese)](README.md) | [English](README_EN.md)

---

## 📦 PyPIからのインストール

このパッケージはPyPIからもインストールできます（準備中）：

```bash
pip install markdown-to-excel
```

インストール後、以下のコマンドで使用できます：

```bash
markdown-to-excel input.md -o output.xlsx
```

詳細は [`docs/PYPI_PUBLISH_GUIDE.md`](docs/PYPI_PUBLISH_GUIDE.md) を参照してください。

---

**バージョン**: 1.0.0  
**最終更新**: 2025-01-15
