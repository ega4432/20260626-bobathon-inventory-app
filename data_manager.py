# 標準ライブラリ
import os
from datetime import datetime
from typing import List, Dict, Optional

# サードパーティライブラリ
import pandas as pd


class DataManager:
    """
    在庫管理システムのデータ操作を担当するクラス。
    
    CSVファイルの読み書き、商品データのCRUD操作、
    履歴管理などを提供する。
    
    Attributes:
        data_dir (str): データディレクトリのパス
        products_file (str): 商品CSVファイルのパス
        history_file (str): 履歴CSVファイルのパス
    """
    
    def __init__(self, data_dir: str = 'data'):
        """
        DataManagerを初期化する。
        
        Args:
            data_dir (str): データディレクトリのパス（デフォルト: 'data'）
        """
        self.data_dir = data_dir
        self.products_file = os.path.join(data_dir, 'products.csv')
        self.history_file = os.path.join(data_dir, 'history.csv')
    
    def get_all_products(self) -> List[Dict[str, any]]:
        """
        全商品を取得する。
        
        Returns:
            List[Dict[str, any]]: 商品データのリスト
        """
        try:
            df = pd.read_csv(self.products_file)
            return df.to_dict('records')
        except FileNotFoundError:
            return []
    
    def get_product_by_id(self, product_id: int) -> Optional[Dict[str, any]]:
        """
        IDで商品を取得する。
        
        Args:
            product_id (int): 商品ID
        
        Returns:
            Optional[Dict[str, any]]: 商品データ、存在しない場合はNone
        """
        df = pd.read_csv(self.products_file)
        product = df[df['id'] == int(product_id)]
        
        if not product.empty:
            return product.iloc[0].to_dict()
        return None
    
    def filter_products_by_category(self, category: str) -> List[Dict[str, any]]:
        """
        カテゴリで商品をフィルタリングする。
        
        Args:
            category (str): フィルタリングするカテゴリ名
        
        Returns:
            List[Dict[str, any]]: フィルタリングされた商品リスト
        
        Raises:
            なし
        """
        try:
            df = pd.read_csv(self.products_file)
        except FileNotFoundError:
            return []
        
        if category:
            df = df[df['category'] == category]
        
        return df.to_dict('records')
    
    def search_products(
        self,
        keyword: str,
        category: Optional[str] = None
    ) -> List[Dict[str, any]]:
        """
        商品名またはカテゴリで商品を検索し、
        オプションでカテゴリフィルタを適用する。
        
        Args:
            keyword (str): 検索キーワード
            category (Optional[str]): フィルタリングするカテゴリ名（オプション）
        
        Returns:
            List[Dict[str, any]]: 検索結果の商品リスト
        
        Raises:
            なし
        """
        try:
            df = pd.read_csv(self.products_file)
        except FileNotFoundError:
            return []
        
        if category:
            df = df[df['category'] == category]
        
        if keyword:
            mask = (
                df['name'].str.contains(keyword, case=False, na=False) |
                df['category'].str.contains(keyword, case=False, na=False)
            )
            df = df[mask]
        
        return df.to_dict('records')
    
    def add_product(
        self,
        name: str,
        category: str,
        quantity: int,
        price: float
    ) -> int:
        """
        新規商品を追加する。
        
        Args:
            name (str): 商品名
            category (str): カテゴリ名
            quantity (int): 初期在庫数
            price (float): 単価
        
        Returns:
            int: 追加された商品のID
        """
        df = pd.read_csv(self.products_file)
        new_id = df['id'].max() + 1 if not df.empty else 1
        
        new_product = {
            'id': new_id,
            'name': name,
            'category': category,
            'quantity': quantity,
            'price': price,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        df = pd.concat([df, pd.DataFrame([new_product])], ignore_index=True)
        df.to_csv(self.products_file, index=False)
        
        # 初期在庫がある場合は履歴に記録
        if quantity > 0:
            self.add_history(new_id, name, '入庫', quantity, quantity)
        
        return new_id
    
    def update_product_quantity(
        self,
        product_id: int,
        quantity_change: int,
        action: str
    ) -> bool:
        """
        商品の在庫数を更新する。
        
        Args:
            product_id (int): 商品ID
            quantity_change (int): 在庫変化量（正の値は入庫、負の値は出庫）
            action (str): 操作種別（'入庫' または '出庫'）
        
        Returns:
            bool: 更新成功時はTrue、失敗時はFalse
        """
        df = pd.read_csv(self.products_file)
        idx = df[df['id'] == int(product_id)].index
        
        if len(idx) == 0:
            return False
        
        current_quantity = df.loc[idx[0], 'quantity']
        new_quantity = current_quantity + quantity_change
        
        # 在庫不足を防ぐため、出庫時はマイナスチェックを実施
        if new_quantity < 0:
            return False
        
        df.loc[idx[0], 'quantity'] = new_quantity
        df.to_csv(self.products_file, index=False)
        
        product_name = df.loc[idx[0], 'name']
        self.add_history(product_id, product_name, action, quantity_change, new_quantity)
        
        return True
    
    def get_all_history(self) -> List[Dict[str, any]]:
        """
        全入出庫履歴を取得する。
        
        Returns:
            List[Dict[str, any]]: 履歴データのリスト（日時降順）
        """
        try:
            df = pd.read_csv(self.history_file)
            df = df.sort_values('timestamp', ascending=False)
            return df.to_dict('records')
        except FileNotFoundError:
            return []
    
    def get_product_history(self, product_id: int) -> List[Dict[str, any]]:
        """
        特定商品の入出庫履歴を取得する。
        
        Args:
            product_id (int): 商品ID
        
        Returns:
            List[Dict[str, any]]: 履歴データのリスト（日時降順）
        """
        df = pd.read_csv(self.history_file)
        history = df[df['product_id'] == int(product_id)]
        history = history.sort_values('timestamp', ascending=False)
        return history.to_dict('records')
    
    def add_history(
        self,
        product_id: int,
        product_name: str,
        action: str,
        quantity_change: int,
        quantity_after: int
    ) -> None:
        """
        入出庫履歴を追加する。
        
        Args:
            product_id (int): 商品ID
            product_name (str): 商品名
            action (str): 操作種別（'入庫' または '出庫'）
            quantity_change (int): 数量変化
            quantity_after (int): 操作後の在庫数
        """
        df = pd.read_csv(self.history_file)
        new_id = df['id'].max() + 1 if not df.empty else 1
        
        new_history = {
            'id': new_id,
            'product_id': product_id,
            'product_name': product_name,
            'action': action,
            'quantity_change': quantity_change,
            'quantity_after': quantity_after,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        df = pd.concat([df, pd.DataFrame([new_history])], ignore_index=True)
        df.to_csv(self.history_file, index=False)
    
    def get_categories(self) -> List[str]:
        """
        全カテゴリのリストを取得する。
        
        Returns:
            List[str]: カテゴリ名のリスト（ソート済み）
        
        Raises:
            なし
        """
        try:
            df = pd.read_csv(self.products_file)
        except FileNotFoundError:
            return []
        
        categories = (
            df['category']
            .dropna()
            .astype(str)
            .sort_values()
            .unique()
            .tolist()
        )
        return categories
    
    def get_summary_stats(self) -> Dict[str, any]:
        """
        在庫サマリー統計を取得する。
        
        Returns:
            Dict[str, any]: サマリー統計（総商品数、総在庫数、総在庫額、カテゴリ数）
        """
        df = pd.read_csv(self.products_file)
        
        return {
            'total_products': len(df),
            'total_quantity': int(df['quantity'].sum()),
            'total_value': float((df['quantity'] * df['price']).sum()),
            'categories': len(df['category'].unique())
        }
