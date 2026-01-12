# Markdown-to-Excel 改善計画書

## 📋 概要

本計画書は、Markdown-to-Excelプロジェクトの改善案をすべて反映するための詳細な実装計画です。

## 🎯 改善目標

1. **デモ・スクリーンショットの追加** - 視覚的な理解を促進
2. **PyPIパッケージ化** - インストール簡略化
3. **英語READMEの追加** - 国際化対応
4. **GitHub Actions CI/CD** - 自動化と品質保証
5. **実用例・ユースケースの追加** - 具体的な活用方法の提示

---

## 📅 実装フェーズ

### Phase 1: 基盤整備（優先度: 高）

#### 1.1 GitHub Actions CI/CD セットアップ
**目的**: 自動テストと品質保証の実現

**タスク**:
- [ ] `.github/workflows/ci.yml` 作成
  - Python 3.8, 3.9, 3.10, 3.11, 3.12 でのテスト
  - pytest実行とカバレッジレポート
  - black, mypy, ruff によるコード品質チェック
  - セキュリティスキャン（pip-audit）
- [ ] `.github/workflows/release.yml` 作成
  - タグ作成時の自動リリース
  - PyPIへの自動公開（オプション）
- [ ] `pytest.ini` または `pyproject.toml` にpytest設定追加
  - カバレッジ設定
  - テストマーカー定義

**成果物**:
- `.github/workflows/ci.yml`
- `.github/workflows/release.yml`
- 更新された `pyproject.toml`

**見積もり**: 2-3時間

---

#### 1.2 PyPIパッケージ化準備
**目的**: `pip install markdown-to-excel` でインストール可能にする

**タスク**:
- [ ] `pyproject.toml` の更新
  - `[project.scripts]` セクション追加（CLIコマンド定義）
  - `[project.urls]` セクション追加（GitHub、ドキュメントリンク）
  - `classifiers` 追加（PyPI分類）
  - `keywords` 追加（検索性向上）
- [ ] `src/__init__.py` の更新
  - パッケージバージョン定義
  - 主要クラスのエクスポート
- [ ] `LICENSE` ファイル作成（MIT License）
- [ ] `MANIFEST.in` 作成（パッケージに含めるファイル定義）
- [ ] ビルド・テストスクリプト作成
  - `scripts/build.sh` - パッケージビルド
  - `scripts/test_package.sh` - パッケージインストールテスト

**成果物**:
- 更新された `pyproject.toml`
- `LICENSE`
- `MANIFEST.in`
- `scripts/build.sh`
- `scripts/test_package.sh`

**見積もり**: 3-4時間

---

### Phase 2: ドキュメント強化（優先度: 高）

#### 2.1 英語README作成
**目的**: 国際的なユーザーへの対応

**タスク**:
- [ ] `README_EN.md` 作成
  - 日本語READMEの完全な翻訳
  - 英語圏ユーザー向けの表現調整
  - インストール方法（PyPI経由も含む）
- [ ] メインREADMEに言語切り替えリンク追加
- [ ] 両READMEの同期維持方法の文書化

**成果物**:
- `README_EN.md`
- 更新された `README.md`（言語切り替えリンク）

**見積もり**: 2-3時間

---

#### 2.2 実用例・ユースケース追加
**目的**: 具体的な活用方法の提示

**タスク**:
- [ ] `docs/examples/` ディレクトリ作成
- [ ] 実用例Markdownファイル作成
  - `docs/examples/example1_data_analysis.md` - データ分析用
  - `docs/examples/example2_team_report.md` - チームレポート用
  - `docs/examples/example3_ci_automation.md` - CI/CD自動化用
- [ ] 各例に対応するサンプルMarkdownファイル作成
  - `fixtures/example_data_analysis.md`
  - `fixtures/example_team_report.md`
  - `fixtures/example_ci_automation.md`
- [ ] READMEに「実用例」セクション追加
  - 各ユースケースの説明
  - サンプルファイルへのリンク

**成果物**:
- `docs/examples/` ディレクトリとファイル群
- `fixtures/` に追加サンプルファイル
- 更新された `README.md`

**見積もり**: 3-4時間

---

### Phase 3: ビジュアル強化（優先度: 中）

#### 3.1 デモ・スクリーンショット作成
**目的**: 視覚的な理解促進

**タスク**:
- [ ] `docs/images/` ディレクトリ作成
- [ ] スクリーンショット撮影
  - 変換前のMarkdownファイル（エディタ画面）
  - 変換後のExcelファイル（Excel画面）
  - 複数シートの例
- [ ] アニメーションGIF作成（オプション）
  - 変換プロセスのデモ
- [ ] READMEに画像埋め込み
  - トップにバナー画像
  - 各セクションに適切な画像
- [ ] `docs/demo.md` 作成
  - 詳細なデモ手順
  - 動画リンク（将来）

**成果物**:
- `docs/images/` ディレクトリと画像ファイル
- 更新された `README.md`（画像埋め込み）
- `docs/demo.md`

**見積もり**: 2-3時間

---

### Phase 4: パッケージ公開準備（優先度: 中）

#### 4.1 PyPI公開準備
**目的**: パッケージの公開

**タスク**:
- [ ] TestPyPIでのテスト公開
  - `scripts/publish_test.sh` 作成
  - TestPyPIアカウント作成
  - テスト公開と動作確認
- [ ] PyPI公開
  - PyPIアカウント作成
  - APIトークン取得
  - GitHub Secrets設定（CI/CD用）
- [ ] バージョン管理戦略決定
  - Semantic Versioning採用
  - `CHANGELOG.md` 作成
- [ ] リリースノートテンプレート作成
  - `.github/release_template.md`

**成果物**:
- `scripts/publish_test.sh`
- `scripts/publish.sh`
- `CHANGELOG.md`
- `.github/release_template.md`
- GitHub Secrets設定

**見積もり**: 2-3時間

---

## 📊 実装順序と依存関係

```
Phase 1.1 (CI/CD)
    ↓
Phase 1.2 (PyPI準備)
    ↓
Phase 2.1 (英語README)
    ↓
Phase 2.2 (実用例)
    ↓
Phase 3.1 (スクリーンショット)
    ↓
Phase 4.1 (PyPI公開)
```

## 🛠️ 技術スタック

### 既存技術
- Python 3.8+
- markdown-it-py
- pandas
- openpyxl
- pytest

### 追加技術
- GitHub Actions
- PyPI (twine, build)
- 画像編集ツール（スクリーンショット用）

## 📝 チェックリスト

### Phase 1: 基盤整備
- [ ] CI/CDワークフロー作成
- [ ] PyPIパッケージ設定
- [ ] LICENSE追加
- [ ] ビルドスクリプト作成

### Phase 2: ドキュメント強化
- [ ] 英語README作成
- [ ] 実用例ドキュメント作成
- [ ] サンプルファイル追加

### Phase 3: ビジュアル強化
- [ ] スクリーンショット撮影
- [ ] READMEに画像追加
- [ ] デモドキュメント作成

### Phase 4: パッケージ公開
- [ ] TestPyPIテスト
- [ ] PyPI公開
- [ ] リリースノート作成

## ⏱️ 総見積もり時間

- Phase 1: 5-7時間
- Phase 2: 5-7時間
- Phase 3: 2-3時間
- Phase 4: 2-3時間

**合計: 14-20時間**

## 🎯 成功基準

1. ✅ GitHub Actionsで自動テストが成功する
2. ✅ `pip install markdown-to-excel` でインストール可能
3. ✅ 英語READMEが完全に翻訳されている
4. ✅ 3つ以上の実用例が提供されている
5. ✅ READMEにスクリーンショットが含まれている
6. ✅ PyPIにパッケージが公開されている（オプション）

## 📌 注意事項

- 各フェーズは独立して実装可能だが、依存関係を考慮
- PyPI公開は任意（TestPyPIでのテストは推奨）
- スクリーンショットは実際の変換結果を使用
- 英語READMEは定期的に日本語版と同期する必要がある

## 🔄 継続的改善

- ユーザーフィードバックに基づく改善
- 新機能追加時のドキュメント更新
- パフォーマンス最適化
- セキュリティアップデート

---

**作成日**: 2025-01-15  
**最終更新**: 2025-01-15  
**バージョン**: 1.0.0
