# Markdown to Excel Converter 要件定義書

## 1. プロジェクト概要

### 1.1 プロジェクト名
Markdown to Excel Converter

### 1.2 プロジェクト目的
Markdownファイルを意味構造を100%保持したまま、Excel形式（.xlsx）に変換するツールを提供する。

### 1.3 背景
- Markdown形式で管理されているデータをExcelで分析・共有する必要がある
- 変換時の意味構造の保持が重要
- 決定論的・再現可能な変換が求められる
- チーム・CI・自動化での利用を想定

### 1.4 スコープ
- 入力: Markdownファイル（.md）
- 出力: Excelファイル（.xlsx）
- 対象: テーブル、見出し、リスト、コードブロック等を含むMarkdown

---

## 2. 機能要件

### 2.1 コア機能

#### FR-001: Markdownパース機能
- **要件**: MarkdownファイルをAST（抽象構文木）に変換する
- **入力**: Markdown文字列
- **出力**: 構造化されたAST
- **詳細**:
  - 見出し階層（H1-H6）の認識
  - テーブルの検出と解析
  - リスト（順序付き・順序なし）の認識
  - コードブロックの検出
  - ブロッククォートの検出

#### FR-002: 意味構造解決機能
- **要件**: ASTから意味単位を抽出する
- **入力**: Markdown AST
- **出力**: 意味単位リスト（Sheet候補）
- **詳細**:
  - H1見出しをSheet境界として認識
  - H2見出しをセクション識別子として認識
  - 各意味単位に関連コンテンツを関連付け

#### FR-003: テーブル正規化機能
- **要件**: Markdownテーブルを正規化されたデータ構造に変換する
- **入力**: テーブルASTノード
- **出力**: 正規化されたテーブルデータ（DataFrame相当）
- **詳細**:
  - ヘッダ行の自動検出
  - 空セルの処理
  - データ型の推論（可能な限り）

#### FR-004: Excel Schema設計機能
- **要件**: 意味単位からExcel Schemaを設計する
- **入力**: 意味単位リスト
- **出力**: Excel Schema構造体
- **詳細**:
  - Sheet名の生成（snake_case変換）
  - Column定義の生成（snake_case変換）
  - データ型マッピング
  - Row展開

#### FR-005: Excel生成機能
- **要件**: Excel SchemaからExcelファイルを生成する
- **入力**: Excel Schema構造体
- **出力**: Excelファイル（.xlsx）
- **詳細**:
  - 複数Sheetの生成
  - Header行のfreeze
  - 太字・等幅フォントの適用
  - 列幅の自動調整

#### FR-006: 検証機能
- **要件**: 生成されたExcel Schemaの検証を行う
- **入力**: Excel Schema構造体、Markdown AST
- **出力**: 検証結果（エラー/警告リスト）
- **詳細**:
  - データ欠損チェック
  - 型整合性チェック
  - 構造整合性チェック（Markdownとの整合性）

### 2.2 CLI機能

#### FR-007: コマンドラインインターフェース
- **要件**: コマンドラインから変換を実行可能にする
- **コマンド**: `python src/main.py <input> [options]`
- **オプション**:
  - `-o, --output`: 出力ファイルパス（デフォルト: 入力ファイル名.xlsx）
  - `--style`: Excelスタイル（standard/spec/table_heavy、デフォルト: standard）
  - `--locale`: ロケール（ja-JP/en-US、デフォルト: ja-JP）

### 2.3 変換ルール

#### FR-008: Markdown→Excel変換マッピング
- H1見出し → 新規Sheet（意味単位）
- H2見出し → セクションヘッダ行
- テーブル → Excel Table（構造保持）
- リスト → 縦方向セル（order保持）
- コードブロック → 別Sheetまたはcomment
- ブロッククォート → comment
- 太字 → 太字フォント
- インラインコード → 等幅フォント

---

## 3. 非機能要件

### 3.1 パフォーマンス

#### NFR-001: 処理速度
- 小規模ファイル（<1MB）: 5秒以内
- 中規模ファイル（1-10MB）: 30秒以内
- 大規模ファイル（>10MB）: 2分以内

### 3.2 信頼性

#### NFR-002: エラーハンドリング
- 入力ファイルの存在確認
- 不正なMarkdown形式への対応
- メモリ不足時の適切なエラーメッセージ

#### NFR-003: 決定論的変換
- 同じ入力に対して常に同じ出力を生成
- 推測・補完を一切行わない
- 再現性の保証

### 3.3 保守性

#### NFR-004: コード品質
- 型ヒント必須（mypy strictモード対応）
- テストカバレッジ80%以上
- PEP 8準拠

#### NFR-005: ドキュメント
- README.md: 使用方法、インストール手順
- コード内docstring（Google形式）
- アーキテクチャ説明（最小限）

### 3.4 互換性

#### NFR-006: Pythonバージョン
- Python 3.8以上をサポート

#### NFR-007: Excel形式
- Excel 2007以降（.xlsx形式）をサポート
- openpyxlライブラリを使用

---

## 4. 制約事項

### 4.1 機能制約

#### CON-001: 入力制約
- Markdownファイルのみを対象とする
- 画像埋め込みは非対応（将来拡張可能）

#### CON-002: 出力制約
- Excel形式（.xlsx）のみを出力
- CSV出力は非対応（将来拡張可能）

### 4.2 設計制約

#### CON-003: グローバル禁止ルール
以下の動作は厳禁:
- 説明文の出力
- 推測・補完
- Markdownに存在しない情報の生成
- 意味解釈の変更

#### CON-004: 命名規則
- Sheet名: snake_case
- Column名: snake_case
- 1 Sheet = 1 意味単位

### 4.3 技術制約

#### CON-005: 依存ライブラリ
- markdown-it-py: Markdownパース
- pandas: データ構造操作
- openpyxl: Excel生成
- pydantic: データモデル検証

---

## 5. 入出力仕様

### 5.1 入力仕様

#### 入力形式
- ファイル形式: Markdown（.md）
- 文字エンコーディング: UTF-8
- 最大ファイルサイズ: 100MB（推奨: 10MB以下）

#### 入力例
```markdown
# Sheet1

## Section

| Name | Age | City |
|------|-----|------|
| Alice | 30 | Tokyo |
| Bob | 25 | Osaka |
```

### 5.2 出力仕様

#### 出力形式
- ファイル形式: Excel（.xlsx）
- 文字エンコーディング: UTF-8
- Sheet構成: H1見出しごとにSheet分割

#### 出力例
- Sheet名: "sheet1" (snake_case)
- Column名: "name", "age", "city" (snake_case)
- Header行: 太字、freeze
- データ行: テーブルデータ

---

## 6. システム構成

### 6.1 アーキテクチャ

```
Markdown Input
   ↓
[Agent_MD_Parser]
   ↓
[Agent_Semantic_Resolver]
   ↓
[Agent_Table_Normalizer]
   ↓
[Agent_Excel_Schema_Designer]
   ↓
[Agent_Formatter]
   ↓
[Agent_Validator]
   ↓
Excel Output
```

### 6.2 モジュール構成

- `src/agents/`: 6つのエージェントモジュール
- `src/models/`: データモデル定義
- `src/utils/`: ユーティリティモジュール
- `src/main.py`: CLIエントリーポイント
- `tests/`: テストスイート

---

## 7. 使用技術

### 7.1 プログラミング言語
- Python 3.8+

### 7.2 主要ライブラリ
- markdown-it-py (3.0+): Markdownパース
- pandas (2.1+): データ構造操作
- openpyxl (3.1+): Excel生成
- pydantic (2.5+): データモデル検証
- pytest (7.4+): テストフレームワーク

### 7.3 開発ツール
- black: コードフォーマッタ
- mypy: 型チェック
- ruff: リンター

---

## 8. テスト要件

### 8.1 単体テスト
- 各エージェントの単体テスト
- データモデルのテスト
- カバレッジ80%以上

### 8.2 統合テスト
- エンドツーエンドテスト
- 複数パターンのMarkdownで検証

### 8.3 回帰テスト
- 仕様達成状態の確認
- 推測行動ゼロ
- 再現性の確認

---

## 9. 品質基準

### 9.1 コード品質
- 型ヒント必須
- PEP 8準拠
- テストカバレッジ80%以上
- リンターエラーゼロ

### 9.2 ドキュメント品質
- README.md: 使用方法、インストール手順
- コード内docstring（Google形式）
- 要件定義書（本資料）

---

## 10. 将来拡張

### 10.1 機能拡張候補
- CSV出力対応
- 画像埋め込み対応
- Notion API連携
- Google Sheets連携
- PR自動生成パイプライン
- Cursor Rulebook化

### 10.2 パフォーマンス改善
- 大規模ファイル対応の最適化
- 並列処理の導入

---

## 11. 用語集

### 11.1 技術用語
- **AST**: Abstract Syntax Tree（抽象構文木）
- **Schema**: データ構造の定義
- **snake_case**: 単語をアンダースコアで連結する命名規則

### 11.2 ドメイン用語
- **意味単位**: H1見出しで区切られた論理的な単位
- **Sheet**: Excelのワークシート
- **Column**: Excelの列
- **Row**: Excelの行

---

## 12. 参考資料

- 仕様書: `markdown_to_excel_spec.md`
- 実装コード: `src/`
- テストコード: `tests/`
- README: `README.md`

---

**バージョン**: 1.0  
**作成日**: 2025-01-15  
**最終更新**: 2025-01-15
