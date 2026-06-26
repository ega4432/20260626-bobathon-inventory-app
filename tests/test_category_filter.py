import tempfile
import unittest
from pathlib import Path

from app import app
from data_manager import DataManager


class DataManagerCategoryFilterTest(unittest.TestCase):
    """カテゴリフィルタ関連のDataManagerテスト。"""

    def setUp(self):
        """テスト用CSVを準備する。"""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.temp_dir.name)
        self.products_file = self.data_dir / 'products.csv'
        self.history_file = self.data_dir / 'history.csv'

        self.products_file.write_text(
            '\n'.join(
                [
                    'id,name,category,quantity,price,created_at',
                    '1,ノートパソコン,電子機器,10,120000,2026-01-15 10:00:00',
                    '2,マウス,周辺機器,50,2500,2026-01-16 11:30:00',
                    '3,ノート,文房具,20,300,2026-01-17 09:00:00',
                    '4,付箋,文房具,15,200,2026-01-18 09:00:00',
                ]
            ),
            encoding='utf-8'
        )
        self.history_file.write_text(
            'id,product_id,product_name,action,quantity_change,quantity_after,timestamp\n',
            encoding='utf-8'
        )
        self.data_manager = DataManager(data_dir=str(self.data_dir))

    def tearDown(self):
        """一時ディレクトリを削除する。"""
        self.temp_dir.cleanup()

    def test_filter_products_by_category_returns_only_selected_category(self):
        """カテゴリ一致商品のみ返すことを確認する。"""
        products = self.data_manager.filter_products_by_category('文房具')

        self.assertEqual(len(products), 2)
        self.assertTrue(all(product['category'] == '文房具' for product in products))

    def test_search_products_applies_category_before_keyword(self):
        """カテゴリと検索キーワードが併用できることを確認する。"""
        products = self.data_manager.search_products('ノート', '文房具')

        self.assertEqual(len(products), 1)
        self.assertEqual(products[0]['name'], 'ノート')

    def test_get_categories_returns_sorted_categories(self):
        """カテゴリ一覧が昇順で返ることを確認する。"""
        categories = self.data_manager.get_categories()

        self.assertEqual(categories, ['周辺機器', '文房具', '電子機器'])


class ProductsRouteCategoryFilterTest(unittest.TestCase):
    """商品一覧画面のカテゴリフィルタ統合テスト。"""

    def setUp(self):
        """Flaskテストクライアントを準備する。"""
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_products_route_keeps_category_filter_in_response(self):
        """カテゴリ指定時にフィルタ結果と状態表示が返ることを確認する。"""
        response = self.client.get('/products?category=電子機器')

        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('カテゴリ: 電子機器', html)
        self.assertIn('ノートパソコン', html)
        self.assertNotIn('マウス', html)

    def test_products_route_combines_search_and_category_filter(self):
        """検索とカテゴリの併用結果が返ることを確認する。"""
        response = self.client.get('/products?search=ノート&category=電子機器')

        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('ノートパソコン', html)
        self.assertNotIn('モニター', html)


if __name__ == '__main__':
    unittest.main()

# Made with Bob
