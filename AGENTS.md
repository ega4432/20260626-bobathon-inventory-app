# AGENTS.md - 在庫管理システム開発ガイド

## 📋 プロジェクト概要

### プロジェクト名
在庫管理システム（Inventory Management System）

### 目的
中小企業向けのシンプルなWebベース在庫管理アプリケーション。リアルタイムな在庫状況の可視化、入出庫履歴の追跡、効率的な在庫管理業務を実現する。

### 対象ユーザー
- 在庫管理担当者（入出庫処理、在庫確認）
- 倉庫管理者（在庫監視、発注判断）
- 経営層（サマリー確認、経営判断）

### 想定規模
- 同時利用: 5〜10名
- 管理商品数: 100〜1,000品目

---

## 📁 ディレクトリ構造

```
inventory-app/
├── app.py                          # Flaskアプリケーションのメインファイル（ルーティング定義）
├── data_manager.py                 # データ操作ロジック（CSV読み書き、CRUD操作）
├── requirements.txt                # Python依存パッケージ一覧
├── README.md                       # プロジェクト説明書
│
├── data/                           # データ保存ディレクトリ
│   ├── products.csv               # 商品マスタデータ
│   └── history.csv                # 入出庫履歴データ
│
├── doc/                           # ドキュメント
│   └── requirements-specification.md  # 要件定義書
│
├── logs/                          # ログファイル（自動生成）
│   ├── combined.log              # 全ログ
│   └── error.log                 # エラーログ
│
├── static/                        # 静的ファイル
│   └── style.css                 # カスタムCSS
│
└── templates/                     # Jinjaテンプレート
    ├── base.html                 # ベーステンプレート（共通レイアウト）
    ├── index.html                # ダッシュボード
    ├── products.html             # 商品管理画面
    └── history.html              # 履歴管理画面
```

---

## 🛠 テクノロジースタック

### バックエンド
- **Python**: 3.11+
- **Flask**: 3.0.0（軽量Webフレームワーク）
- **pandas**: 2.1.4（データ処理・CSV操作）
- **Werkzeug**: 3.0.1（WSGI ユーティリティ）

### フロントエンド
- **HTML5**: セマンティックマークアップ
- **Bootstrap 5.3**: レスポンシブUIフレームワーク
- **Bootstrap Icons**: アイコンライブラリ
- **カスタムCSS**: ブランディングとUX向上

### データストレージ
- **CSV形式**: products.csv（商品データ）、history.csv（履歴データ）
- **理由**: シンプルさ、可搬性、SQLite不使用の要件

### 依存関係
```
Flask==3.0.0
pandas==2.1.4
Werkzeug==3.0.1
```

---

## 🏗 アーキテクチャパターンと規則

### アーキテクチャパターン
**MVCパターン（Model-View-Controller）の簡易版**

```
┌─────────────┐
│   Browser   │
└──────┬──────┘
       │ HTTP Request
       ▼
┌─────────────────────────────────┐
│  app.py (Controller/Router)     │
│  - ルーティング定義              │
│  - リクエスト処理                │
│  - レスポンス生成                │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  data_manager.py (Model)        │
│  - ビジネスロジック              │
│  - データ操作（CRUD）            │
│  - CSV読み書き                   │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  data/*.csv (Data Layer)        │
│  - products.csv                 │
│  - history.csv                  │
└─────────────────────────────────┘
       ▲
       │
┌──────┴──────────────────────────┐
│  templates/*.html (View)        │
│  - Jinjaテンプレート             │
│  - UI表示ロジック                │
└─────────────────────────────────┘
```

#### 3. データフロー
```
ユーザー操作
  ↓
app.py（ルート関数）
  ↓
data_manager.py（データ操作）
  ↓
CSV読み書き
  ↓
data_manager.py（データ返却）
  ↓
app.py（テンプレートレンダリング）
  ↓
HTML表示
```

#### 4. エラーハンドリング
- **必須項目チェック**: フォーム送信時にバリデーション
- **在庫不足チェック**: 出庫時にマイナス在庫を防止
- **ファイル読込エラー**: FileNotFoundErrorをキャッチし空リスト返却
- **フラッシュメッセージ**: 成功/エラーをユーザーに通知

#### 5. データ構造

**products.csv**
```csv
id,name,category,quantity,price,created_at
1,商品A,カテゴリ1,100,1000,2024-01-01 10:00:00
```

**history.csv**
```csv
id,product_id,product_name,action,quantity_change,quantity_after,timestamp
1,1,商品A,入庫,50,150,2024-01-01 11:00:00
```

---

## 🔄 主要な処理フロー

### 1. 商品追加フロー
```
POST /products/add
  ↓
app.add_product()
  ↓
DataManager.add_product()
  ├─ 新規ID採番
  ├─ products.csvに追加
  └─ 初期在庫>0なら履歴作成
  ↓
リダイレクト → /products
```

### 2. 在庫更新フロー
```
POST /products/<id>/update
  ↓
app.update_product()
  ├─ 入庫: quantity_change = +数量
  └─ 出庫: quantity_change = -数量
  ↓
DataManager.update_product_quantity()
  ├─ 在庫不足チェック
  ├─ products.csv更新
  └─ history.csv追加
  ↓
リダイレクト → /products
```

### 3. ダッシュボード表示フロー
```
GET /
  ↓
app.index()
  ↓
DataManager.get_summary_stats()
  └─ 総商品数、総在庫数、総在庫額、カテゴリ数を計算
  ↓
DataManager.get_all_history()[:5]
  └─ 最新5件の履歴取得
  ↓
render_template('index.html')
```

---

## 🎨 UI/UXパターン

### カラースキーム
- **プライマリ**: 青（#0d6efd）- ナビゲーション、主要ボタン
- **成功/入庫**: 緑（#198754）- 入庫操作、成功メッセージ
- **危険/出庫**: 赤（#dc3545）- 出庫操作、エラーメッセージ
- **警告**: 黄（#ffc107）- 在庫不足警告
- **情報**: 水色（#0dcaf0）- 情報表示

### レイアウトパターン
- **ナビゲーション**: 固定トップバー、アクティブ状態表示
- **カード**: サマリー情報、テーブルコンテナ
- **モーダル**: 商品追加、在庫更新フォーム
- **テーブル**: 商品一覧、履歴一覧
- **バッジ**: 在庫状態、操作種別の視覚化

---

## 🚀 開発・デプロイ手順

### セットアップ
```bash
# 仮想環境作成
python -m venv venv

# 仮想環境有効化（macOS/Linux）
source venv/bin/activate

# 依存パッケージインストール
pip install -r requirements.txt
```

### 起動
```bash
# 開発サーバー起動
python app.py

# アクセス: http://localhost:5001
```

### データ初期化
- `data/products.csv`と`data/history.csv`が存在しない場合は手動作成
- CSVヘッダーは各ファイルの構造に従う

---

## ⚠️ 制約事項と注意点

### 技術的制約
- **データベース不使用**: CSV形式のみ（同時書き込み排他制御なし）
- **認証機能なし**: ローカル環境での実行想定
- **画像管理なし**: 商品画像の保存・表示機能なし
- **複数拠点非対応**: 単一拠点のみ

### パフォーマンス制約
- **応答時間**: 2秒以内（目標）
- **同時接続**: 10ユーザーまで
- **商品数**: 1,000件まで推奨

### セキュリティ
- **secret_key**: 本番環境では環境変数から読み込むこと
- **入力検証**: XSS対策としてFlaskの自動エスケープを利用
- **CSRF対策**: 将来的にFlask-WTFの導入を推奨

---

## 📝 今後の拡張案

1. **データベース移行**: SQLite/PostgreSQLへの移行
2. **ユーザー認証**: Flask-Loginによる認証機能
3. **API化**: RESTful API提供
4. **レポート機能**: 在庫推移グラフ、発注推奨機能
5. **バーコード対応**: 商品スキャン機能
6. **通知機能**: 在庫不足アラート

---

## 📚 参考リソース

- **Flask公式ドキュメント**: https://flask.palletsprojects.com/
- **pandas公式ドキュメント**: https://pandas.pydata.org/docs/
- **Bootstrap 5ドキュメント**: https://getbootstrap.com/docs/5.3/
- **要件定義書**: `doc/requirements-specification.md`

---

**最終更新**: 2026-06-26  
**バージョン**: 1.0  
**作成者**: Bob (AI Assistant)