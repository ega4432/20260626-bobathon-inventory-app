# Python コーディング規約

このドキュメントは、在庫管理システムプロジェクトにおけるPythonコードの品質と一貫性を保つための規約です。

---

## 1. 命名規則

### ファイル名
- **形式**: `snake_case`
- **例**: `data_manager.py`, `app.py`

### クラス名
- **形式**: `PascalCase`
- **例**: `DataManager`, `ProductModel`

### 関数/メソッド名
- **形式**: `snake_case`
- **例**: `get_all_products()`, `update_quantity()`

### 変数名
- **形式**: `snake_case`
- **例**: `product_id`, `total_quantity`

### 定数
- **形式**: `UPPER_SNAKE_CASE`
- **例**: `DATA_DIR`, `MAX_PRODUCTS`

### プライベート変数
- **形式**: `_snake_case`（アンダースコアで始める）
- **例**: `_internal_state`, `_cache`

### 命名の原則
- 説明的な名前を使用すること
- 単一文字や略語は避ける（ループカウンタの `i`, `j` は例外）
- 意図が明確に伝わる名前を選ぶ

**良い例**:
```python
product_count = len(products)
user_email = "user@example.com"
```

**悪い例**:
```python
pc = len(products)  # 略語
x = "user@example.com"  # 意味不明
```

---

## 2. Docstring（ドキュメント文字列）

### 必須要件
- すべての関数とクラスにDocstringを記述すること
- 日本語で記述すること

### 関数のDocstring
以下を含める：
- **概要**: 関数の目的
- **Args**: 引数の説明
- **Returns**: 戻り値の説明
- **Raises**: 発生する可能性のある例外

**例**:
```python
def update_product_quantity(product_id: int, quantity_change: int, action: str) -> bool:
    """
    商品の在庫数を更新する。
    
    Args:
        product_id (int): 商品ID
        quantity_change (int): 在庫変化量（正の値は入庫、負の値は出庫）
        action (str): 操作種別（'入庫' または '出庫'）
    
    Returns:
        bool: 更新成功時はTrue、失敗時はFalse
    
    Raises:
        ValueError: product_idが無効な場合
        FileNotFoundError: CSVファイルが存在しない場合
    """
    pass
```

### クラスのDocstring
以下を含める：
- **クラスの目的**: 何をするクラスか
- **Attributes**: クラス属性の説明

**例**:
```python
class DataManager:
    """
    在庫管理システムのデータ操作を担当するクラス。
    
    CSVファイルの読み書き、商品データのCRUD操作、
    履歴管理などを提供する。
    
    Attributes:
        DD (str): データディレクトリのパス
        pf (str): 商品CSVファイルのパス
        hf (str): 履歴CSVファイルのパス
    """
    pass
```

---

## 3. Import の順序

以下の順序で整理し、各グループ間に空行を入れる：

1. **標準ライブラリ**
2. **サードパーティライブラリ**
3. **ローカルモジュール**

**例**:
```python
# 標準ライブラリ
import os
from datetime import datetime
from typing import List, Dict, Optional

# サードパーティライブラリ
import pandas as pd
from flask import Flask, render_template, request

# ローカルモジュール
from data_manager import DataManager
from utils import format_currency
```

---

## 4. コードフォーマット

### 行の長さ
- **最大**: 100文字まで
- 長い行は適切に改行し、可読性を保つこと

**例**:
```python
# 良い例
result = some_function(
    parameter1=value1,
    parameter2=value2,
    parameter3=value3
)

# 悪い例
result = some_function(parameter1=value1, parameter2=value2, parameter3=value3, parameter4=value4)
```

### インデント
- **スペース4つ**を使用
- **タブは使用禁止**

### 空行
- **クラス定義の前後**: 2行
- **関数定義の前後**: 2行
- **メソッド間**: 1行

**例**:
```python
import pandas as pd


class DataManager:
    """データ管理クラス"""
    
    def __init__(self):
        """初期化"""
        pass
    
    def get_data(self):
        """データ取得"""
        pass


def standalone_function():
    """スタンドアロン関数"""
    pass
```

---

## 5. コメント規約

### 基本原則
- **日本語**で記述すること
- **「なぜ」を説明**すること（「何を」ではない）
- 自明なコードにはコメント不要
- 複数行のコメントは各行の先頭に `#` を付ける

**良い例**:
```python
# 在庫不足を防ぐため、出庫時はマイナスチェックを実施
if new_quantity < 0:
    return False
```

**悪い例**:
```python
# new_quantityが0未満の場合Falseを返す
if new_quantity < 0:
    return False
```

### 複数行コメント
```python
# この処理は以下の理由で必要：
# 1. CSVファイルの文字コード問題を回避
# 2. pandasのバージョン互換性を保証
# 3. メモリ効率を最適化
df = pd.read_csv(file_path, encoding='utf-8')
```

---

## 6. 例外処理

### 基本原則
- **具体的な例外タイプ**をキャッチすること
- **裸の `except` は使用禁止**
- 必要に応じて `raise` で例外を再送出すること
- 例外情報をログに記録すること

**良い例**:
```python
try:
    df = pd.read_csv(self.pf)
    return df.to_dict('records')
except FileNotFoundError:
    logger.warning(f"ファイルが見つかりません: {self.pf}")
    return []
except pd.errors.EmptyDataError:
    logger.error(f"CSVファイルが空です: {self.pf}")
    return []
except Exception as e:
    logger.error(f"予期しないエラー: {e}")
    raise
```

**悪い例**:
```python
try:
    df = pd.read_csv(self.pf)
    return df.to_dict('records')
except:  # 裸のexceptは禁止
    return []
```

---

## 7. 型ヒント

### 基本原則
- **型ヒント（Type Hints）の使用を推奨**
- `typing` モジュールの `List`, `Dict`, `Optional` などを使用すること

**例**:
```python
from typing import List, Dict, Optional

def get_all_products(self) -> List[Dict[str, any]]:
    """
    全商品を取得する。
    
    Returns:
        List[Dict[str, any]]: 商品データのリスト
    """
    pass

def get_product_by_id(self, product_id: int) -> Optional[Dict[str, any]]:
    """
    IDで商品を取得する。
    
    Args:
        product_id (int): 商品ID
    
    Returns:
        Optional[Dict[str, any]]: 商品データ、存在しない場合はNone
    """
    pass
```

---

## 8. コードスタイル

### リスト内包表記
- **シンプルな処理のみ**に使用
- 複雑な処理は通常のループを使用

**良い例**:
```python
# シンプルな処理
squares = [x**2 for x in range(10)]

# 複雑な処理は通常のループ
results = []
for item in items:
    if item.is_valid():
        processed = item.process()
        if processed:
            results.append(processed)
```

### 文字列フォーマット
- **f-string を優先使用**（Python 3.6+）
- `format()` メソッドも可
- `%` フォーマットは禁止

**良い例**:
```python
name = "商品A"
price = 1000
message = f"商品「{name}」の価格は{price}円です"
```

**悪い例**:
```python
message = "商品「%s」の価格は%d円です" % (name, price)  # 禁止
```

### 関数設計
- **単一責任の原則**に従うこと
- 1つの関数は**最大50行まで**
- 複雑な処理は小さな関数に分割

---

## 9. 禁止事項

以下は**厳格に禁止**：

### ❌ グローバル変数の使用
```python
# 悪い例
global_counter = 0  # 禁止

def increment():
    global global_counter
    global_counter += 1
```

### ❌ 可変デフォルト引数の使用
```python
# 悪い例
def add_item(item, items=[]):  # 禁止
    items.append(item)
    return items

# 良い例
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### ❌ 裸の except によるすべての例外のキャッチ
```python
# 悪い例
try:
    risky_operation()
except:  # 禁止
    pass

# 良い例
try:
    risky_operation()
except ValueError as e:
    logger.error(f"値エラー: {e}")
except Exception as e:
    logger.error(f"予期しないエラー: {e}")
    raise
```

### ❌ from module import * の使用
```python
# 悪い例
from flask import *  # 禁止

# 良い例
from flask import Flask, render_template, request
```

---

## 10. pandas 使用規約

### メソッドチェーン
- メソッドチェーンを優先的に使用すること

**例**:
```python
# 良い例
result = (df
    .query('quantity > 0')
    .sort_values('price', ascending=False)
    .head(10)
)

# 悪い例
result = df.query('quantity > 0')
result = result.sort_values('price', ascending=False)
result = result.head(10)
```

### 条件フィルタリング
- ブール索引を使用すること

**例**:
```python
# 良い例
low_stock = df[df['quantity'] < 10]

# 条件が複雑な場合
mask = (df['quantity'] < 10) & (df['category'] == 'カテゴリA')
low_stock = df[mask]
```

### 列の明示的指定
- 必要な列を明示的に指定すること

**例**:
```python
# 良い例
df = pd.read_csv('products.csv', usecols=['id', 'name', 'quantity'])

# 必要な列のみ選択
result = df[['id', 'name', 'quantity']]
```

---

## 11. プロジェクト固有の規約

### CSV操作
- CSVファイルの読み書きは `data_manager.py` に集約
- エンコーディングは常に `utf-8` を使用
- ファイルが存在しない場合は空リストを返す

### Flask ルーティング
- ルーティング関数は `app.py` に定義
- ビジネスロジックは `data_manager.py` に委譲
- フラッシュメッセージで操作結果を通知

### エラーメッセージ
- ユーザー向けメッセージは日本語で明確に
- ログメッセージには詳細情報を含める

---

## 参考資料

- **PEP 8**: Style Guide for Python Code - https://pep8.org/
- **Flask公式ドキュメント**: https://flask.palletsprojects.com/
- **pandas公式ドキュメント**: https://pandas.pydata.org/docs/

---

## 注意事項

**本規約は強制実施基準です。**

すべてのコード提出前に以下を確認してください：
- [ ] 命名規則に従っているか
- [ ] Docstringが記述されているか
- [ ] 型ヒントが適切に使用されているか
- [ ] 禁止事項に違反していないか
- [ ] コードフォーマットが正しいか

---

**最終更新**: 2026-06-26  
**バージョン**: 1.0  
**作成者**: Bob (AI Assistant)