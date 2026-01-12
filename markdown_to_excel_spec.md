# Markdown → Excel 完全仕様書【完璧版】

## Cursor 前提 / AI駆動開発プロンプト

- Context Engineering MAXモード  
- Cursor最適化 / Token Ultra圧縮  
- Core + Dynamic Agents  
- コードブロック構造化Markdown形式  

---

## 0. 本仕様のゴール（Why this works）

本仕様は以下を同時に満たすことを目的とする。

- Cursor の誤解・推測・暴走を構造的に封殺  
- Markdown の意味構造を100%保持  
- Excel 生成を決定論的・再現可能にする  
- チーム・CI・自動化でそのまま使える  

---

## 1. Cursor挙動前提（重要）

Cursor は以下の特性を持つ前提で設計されている。

- 曖昧な指示は「善意で補完」する  
- 自然言語と生成物を混在させたがる  
- Output が曖昧だと説明文を混ぜる  
- 禁止事項は「先に」「明示的」に書くと最も効く  

> よって本仕様は「やること」より「やらないこと」を強く定義する。

---

## 2. グローバル禁止ルール（最優先）

**GLOBAL RULES (HIGHEST PRIORITY):**

- Do NOT explain
- Do NOT summarize
- Do NOT infer missing data
- Do NOT restructure semantics
- Do NOT add examples
- Do NOT output natural language
- Output ONLY structured markdown blocks

※ このブロックは必ず最上部に置く

---

## 3. Core Design Principles

- 構造 > 見た目  
- 意味 > 形式  
- 差分 > 全量  
- 再現性 > 柔軟性  
- 人間後編集前提  

---

## 4. 全体アーキテクチャ（固定）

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
```

※ Agent は 思考分離のための内部概念  
※ 出力に Agent 名・説明は含めない  

---

## 5. Markdown → Excel 変換ルール（確定版）

| Markdown要素 | Excel変換仕様          |
|:------------|:-----------------------|
| # H1        | 新規Sheet（意味単位）   |
| ## H2       | セクションヘッダ行      |
| Table       | Excel Table（構造保持） |
| List        | 縦方向セル（order保持） |
| Code Block  | 別Sheet or comment     |
| Blockquote  | comment                |
| Bold        | 太字                   |
| inline code | 等幅                   |

---

## 6. Excel Schema 原則

- Sheet 名：snake_case  
- Column 名：snake_case  
- 1 Sheet = 1 意味単位  
- Header 行は freeze  
- 説明列は description  
- データ型は可能な限り明示  

---

## 7. Context（Cursor理解固定用）

```xml
<Context>
  <Input name="markdown_source" description="変換対象Markdown全文"/>
  <Input name="excel_style" description="standard | spec | table_heavy"/>
  <Input name="locale" description="ja-JP | en-US"/>
  <Input name="output_mode" description="xlsx | csv"/>
</Context>
```

---

## 8. Task（1文・動詞1つ）

`markdown_source` を意味構造を保持したまま Excel Schema に変換せよ。

---

## 9. Instructions（厳密）

### 9-1. 前処理

1. Markdown を AST として解析
2. 見出し階層をツリー化
3. 表・リスト・コードを分類

---

### 9-2. 推論（非公開）

```xml
<scratchpad>
- 意味単位ごとに Sheet 分割可否を判断
- 列構造を正規化
- 冗長要素を排除
</scratchpad>
```

※ `<scratchpad>` は絶対に出力しない

---

### 9-3. 出力生成

1. Sheet 構成決定
2. Column 定義生成
3. Row 展開
4. Schema 検証

---

## 10. Output Format（絶対厳守）

```xml
<thinking>
<!-- INTERNAL ONLY / DO NOT OUTPUT -->
</thinking>

<excel_schema>
  <sheet name="sheet_name">
    <columns>
      <column name="id" type="integer"/>
      <column name="description" type="string"/>
    </columns>
    <rows>
      <row>...</row>
    </rows>
  </sheet>
</excel_schema>
```

---

## 11. Constraints & Guardrails

- Markdown に存在しない情報は生成禁止  
- 意味解釈の変更禁止  
- 個人情報検出時は処理停止  
- コメント・説明文出力禁止  
- 差分指定がある場合は差分のみ出力  

---

## 12. Cursor コピペ用【最終プロンプト】

```
GLOBAL RULES:
- Do NOT explain
- Do NOT infer
- Do NOT add content
- Output ONLY structured markdown blocks

You are an AI specialized in deterministic Markdown-to-Excel schema conversion.

<context>
markdown_source: {{MARKDOWN}}
excel_style: standard
locale: ja-JP
output_mode: xlsx
</context>

Task:
Convert markdown_source into excel_schema while preserving semantic structure.

Output:
- excel_schema ONLY
```

---

## 13. 達成状態（この仕様で起きること）

- Cursor の推測行動ほぼゼロ  
- 差分修正 1〜2 回で収束  
- チームで同一結果  
- CI / 自動生成に耐える  
- トークン消費最小  

---

## 14. 次に自然につながる拡張（任意）

- Python（pandas / openpyxl）実装  
- Cursor Rulebook（社内標準）  
- Markdown → Excel 実ファイル生成  
- Notion / Google Sheets 連携  
- PR自動生成パイプライン  
