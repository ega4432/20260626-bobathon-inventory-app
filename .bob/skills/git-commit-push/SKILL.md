# Git Commit & Push Skill

在庫管理アプリ向けの安全なGitコミット・プッシュスキル

---

## 📋 概要

このスキルは、在庫管理アプリの開発において、安全かつ効率的にGitコミット・プッシュを実行するための自動化ツールです。品質チェック、ブランチ保護、ユーザー情報の自動設定などの機能を提供します。

---

## 🎯 主な機能

### 1. ブランチ保護
- **main/developブランチへの直接コミット禁止**
- フィーチャーブランチでの作業を強制
- 誤った直接コミットを防止

### 2. 品質チェック
- **Pythonファイルの構文チェック**
  - `py_compile`による構文検証
  - コミット前にエラーを検出
- **CSVファイルの変更警告**
  - データファイルの変更を検出
  - 確認プロンプトを表示

### 3. Gitユーザー情報の自動設定
- **既存設定の優先使用**
  - グローバル設定を優先的に使用
  - ローカル設定がある場合はそちらを使用
- **未設定時の自動補完**
  - ユーザー名とメールアドレスを対話的に入力
  - リポジトリのローカル設定に保存

### 4. 柔軟なオプション
- コミットのみ実行（プッシュスキップ）
- 品質チェックのスキップ
- 任意のブランチへのプッシュ

---

## 🚀 使用方法

### 基本的な使い方

```bash
# 基本的なコミット＆プッシュ
.bob/skills/git-commit-push/scripts/git_commit_push.sh "feat: 商品追加機能を実装"

# コミットのみ（プッシュしない）
.bob/skills/git-commit-push/scripts/git_commit_push.sh -n "fix: 在庫更新のバグ修正"

# 品質チェックをスキップ
.bob/skills/git-commit-push/scripts/git_commit_push.sh -f "docs: READMEを更新"

# 特定のブランチにプッシュ
.bob/skills/git-commit-push/scripts/git_commit_push.sh -b feature/new-ui "style: UIを改善"
```

### オプション一覧

| オプション | 短縮形 | 説明 |
|-----------|--------|------|
| `--help` | `-h` | ヘルプを表示 |
| `--no-push` | `-n` | コミットのみ実行（プッシュしない） |
| `--force` | `-f` | 品質チェックをスキップ |
| `--branch <name>` | `-b` | 指定したブランチにプッシュ |

---

## 📝 コミットメッセージ規約

### 推奨フォーマット

```
<type>: <subject>

<body>（オプション）

<footer>（オプション）
```

### Type（種別）

| Type | 説明 | 例 |
|------|------|-----|
| `feat` | 新機能 | `feat: 商品検索機能を追加` |
| `fix` | バグ修正 | `fix: 在庫更新時のマイナスチェック修正` |
| `docs` | ドキュメント | `docs: READMEにセットアップ手順を追加` |
| `style` | コードスタイル | `style: PEP 8に準拠するよう修正` |
| `refactor` | リファクタリング | `refactor: DataManagerクラスを整理` |
| `test` | テスト追加 | `test: 商品追加機能のテストを追加` |
| `chore` | その他 | `chore: 依存パッケージを更新` |

### 良い例

```bash
# 新機能追加
.bob/skills/git-commit-push/scripts/git_commit_push.sh "feat: 商品カテゴリフィルター機能を実装"

# バグ修正
.bob/skills/git-commit-push/scripts/git_commit_push.sh "fix: 出庫時の在庫不足チェックを修正"

# ドキュメント更新
.bob/skills/git-commit-push/scripts/git_commit_push.sh "docs: API仕様書を追加"

# リファクタリング
.bob/skills/git-commit-push/scripts/git_commit_push.sh "refactor: コーディング規約に準拠するよう修正"
```

---

## 🔄 ワークフロー

### 1. フィーチャーブランチの作成

```bash
# 新機能開発用ブランチ
git checkout -b feature/product-search

# バグ修正用ブランチ
git checkout -b fix/inventory-update

# ドキュメント更新用ブランチ
git checkout -b docs/api-specification
```

### 2. コード変更

```bash
# ファイルを編集
vim app.py
vim data_manager.py
```

### 3. コミット＆プッシュ

```bash
# スキルを使用してコミット＆プッシュ
.bob/skills/git-commit-push/scripts/git_commit_push.sh "feat: 商品検索機能を実装"
```

### 4. プルリクエスト作成

```bash
# GitHubでプルリクエストを作成
# または GitHub CLIを使用
gh pr create --title "商品検索機能を実装" --body "商品名とカテゴリで検索できるようになりました"
```

---

## ⚙️ 品質チェック詳細

### Pythonファイルの構文チェック

スクリプトは、コミット対象のPythonファイルに対して以下のチェックを実行します：

```bash
python -m py_compile <file.py>
```

- 構文エラーがある場合、コミットを中断
- エラーメッセージを表示
- 修正後に再実行

### CSVファイルの変更警告

データファイル（CSV）の変更を検出した場合：

1. 警告メッセージを表示
2. 続行確認プロンプトを表示
3. `y`（Yes）で続行、それ以外でキャンセル

**理由**: データファイルの誤コミットを防ぐため

---

## 🔐 Gitユーザー情報の設定

### 設定の優先順位

1. **ローカル設定**（リポジトリ固有）
2. **グローバル設定**（ユーザー全体）
3. **対話的入力**（未設定の場合）

### 自動設定の流れ

```
1. ローカル設定を確認
   ↓ 未設定
2. グローバル設定を確認
   ↓ 未設定
3. ユーザーに入力を促す
   ↓
4. ローカル設定に保存
```

### 手動設定（参考）

```bash
# グローバル設定
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# ローカル設定（このリポジトリのみ）
git config --local user.name "Your Name"
git config --local user.email "your.email@example.com"
```

---

## 🚫 エラーハンドリング

### main/developブランチへのコミット試行

```
[ERROR] main/developブランチへの直接コミットは禁止されています
[INFO] フィーチャーブランチを作成してください: git checkout -b feature/your-feature
```

**対処法**: フィーチャーブランチを作成してから再実行

### 構文エラー検出

```
[ERROR] 構文エラー: app.py
```

**対処法**: ファイルを修正してから再実行

### コミットする変更がない

```
[WARNING] コミットする変更がありません
```

**対処法**: ファイルを変更してから再実行

---

## 📊 実行例

### 成功例

```bash
$ .bob/skills/git-commit-push/scripts/git_commit_push.sh "feat: 商品検索機能を実装"

[INFO] 現在のブランチ: feature/product-search
[INFO] Gitユーザー情報を確認中...
[INFO] グローバル設定のユーザー名を使用: Hiroyuki Sano
[INFO] グローバル設定のメールアドレスを使用: hiroyuki@example.com
[INFO] 変更されたファイル:
 M app.py
 M data_manager.py
[INFO] 品質チェックを実行中...
[INFO] Pythonファイルの構文チェック...
[SUCCESS] Pythonファイルの構文チェック完了
[SUCCESS] 品質チェック完了
[INFO] 変更をステージング中...
[INFO] コミットを実行中...
[SUCCESS] コミット完了: a1b2c3d
[INFO] リモートにプッシュ中: origin/feature/product-search
[SUCCESS] プッシュ完了: origin/feature/product-search

[SUCCESS] ===================================
[SUCCESS] Git操作が正常に完了しました
[SUCCESS] ===================================

[INFO] コミット: a1b2c3d
[INFO] ブランチ: feature/product-search
[INFO] メッセージ: feat: 商品検索機能を実装
```

### コミットのみ（プッシュなし）

```bash
$ .bob/skills/git-commit-push/scripts/git_commit_push.sh -n "fix: バグ修正"

[INFO] 現在のブランチ: fix/inventory-bug
[INFO] Gitユーザー情報を確認中...
[INFO] ローカル設定のユーザー名を使用: Hiroyuki Sano
[INFO] ローカル設定のメールアドレスを使用: hiroyuki@example.com
[INFO] 変更されたファイル:
 M data_manager.py
[INFO] 品質チェックを実行中...
[INFO] Pythonファイルの構文チェック...
[SUCCESS] Pythonファイルの構文チェック完了
[SUCCESS] 品質チェック完了
[INFO] 変更をステージング中...
[INFO] コミットを実行中...
[SUCCESS] コミット完了: d4e5f6g
[INFO] プッシュはスキップされました（-n オプション）

[SUCCESS] ===================================
[SUCCESS] Git操作が正常に完了しました
[SUCCESS] ===================================

[INFO] コミット: d4e5f6g
[INFO] ブランチ: fix/inventory-bug
[INFO] メッセージ: fix: バグ修正
```

---

## 🛡️ セキュリティとベストプラクティス

### 1. ブランチ戦略

- **main**: 本番環境用（直接コミット禁止）
- **develop**: 開発環境用（直接コミット禁止）
- **feature/***: 新機能開発用
- **fix/***: バグ修正用
- **docs/***: ドキュメント更新用

### 2. コミット前の確認事項

- [ ] コードが正しく動作するか
- [ ] コーディング規約に準拠しているか
- [ ] 不要なファイルが含まれていないか
- [ ] コミットメッセージが適切か
- [ ] 機密情報が含まれていないか

### 3. 避けるべき行為

- ❌ main/developブランチへの直接コミット
- ❌ 大量のファイルを一度にコミット
- ❌ 意味のないコミットメッセージ（例: "update", "fix"）
- ❌ 機密情報（パスワード、APIキー）のコミット
- ❌ バイナリファイルの不要なコミット

---

## 🔧 トラブルシューティング

### Q1: スクリプトが実行できない

**症状**: `Permission denied` エラー

**解決法**:
```bash
chmod +x .bob/skills/git-commit-push/scripts/git_commit_push.sh
```

### Q2: Pythonの構文チェックでエラー

**症状**: `[ERROR] 構文エラー: app.py`

**解決法**:
1. エディタでファイルを開く
2. 構文エラーを修正
3. スクリプトを再実行

### Q3: リモートにプッシュできない

**症状**: `fatal: unable to access 'https://github.com/...'`

**解決法**:
```bash
# リモートリポジトリの確認
git remote -v

# リモートリポジトリの設定
git remote add origin <repository-url>

# 認証情報の確認
git config --list | grep credential
```

### Q4: ユーザー情報が正しく設定されない

**症状**: コミット後のユーザー情報が間違っている

**解決法**:
```bash
# ローカル設定を確認
git config --local user.name
git config --local user.email

# 手動で設定
git config --local user.name "Your Name"
git config --local user.email "your.email@example.com"
```

---

## 📚 関連ドキュメント

- [AGENTS.md](../../AGENTS.md) - プロジェクト開発ガイド
- [python-coding-standards.md](../../rules/python-coding-standards.md) - Pythonコーディング規約
- [requirements-specification.md](../../../doc/requirements-specification.md) - 要件定義書

---

## 🔄 更新履歴

| バージョン | 日付 | 変更内容 |
|-----------|------|----------|
| 1.0 | 2026-06-26 | 初版リリース |

---

## 📞 サポート

問題が発生した場合は、以下を確認してください：

1. スクリプトに実行権限があるか
2. Gitリポジトリ内で実行しているか
3. Pythonがインストールされているか
4. リモートリポジトリが設定されているか

---

**作成者**: Bob (AI Assistant)  
**最終更新**: 2026-06-26  
**バージョン**: 1.0