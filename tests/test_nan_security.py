"""
NaN脆弱性のセキュリティテスト。

このテストは、ユーザー入力からのNaN注入攻撃を防ぐための
バリデーションが正しく機能することを確認する。
"""

import sys
import os

# プロジェクトルートをパスに追加
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from flask import Flask
from app import app, data_manager


@pytest.fixture
def client():
    """
    Flaskテストクライアントを作成する。
    
    Returns:
        FlaskClient: テスト用クライアント
    """
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.test_client() as client:
        yield client


class TestNaNSecurity:
    """NaN脆弱性のセキュリティテストクラス。"""
    
    def test_add_product_with_nan_quantity(self, client):
        """
        数量にNaNを送信した場合、エラーメッセージが表示されることを確認。
        """
        response = client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': 'nan',
            'price': '1000'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
        assert 'NaN' in response.data.decode('utf-8')
    
    def test_add_product_with_nan_price(self, client):
        """
        価格にNaNを送信した場合、エラーメッセージが表示されることを確認。
        """
        response = client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '10',
            'price': 'NaN'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
        assert 'NaN' in response.data.decode('utf-8')
    
    def test_add_product_with_uppercase_nan(self, client):
        """
        大文字のNANを送信した場合も拒否されることを確認。
        """
        response = client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': 'NAN',
            'price': '1000'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
    
    def test_add_product_with_mixed_case_nan(self, client):
        """
        混合ケースのNaNを送信した場合も拒否されることを確認。
        """
        response = client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '10',
            'price': 'nAn'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
    
    def test_add_product_with_negative_quantity(self, client):
        """
        負の数量を送信した場合、エラーメッセージが表示されることを確認。
        """
        response = client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '-10',
            'price': '1000'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
        assert '0以上' in response.data.decode('utf-8')
    
    def test_add_product_with_negative_price(self, client):
        """
        負の価格を送信した場合、エラーメッセージが表示されることを確認。
        """
        response = client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '10',
            'price': '-1000'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
        assert '0以上' in response.data.decode('utf-8')
    
    def test_add_product_with_valid_data(self, client):
        """
        正常なデータを送信した場合、商品が追加されることを確認。
        """
        response = client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '10',
            'price': '1000'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '追加しました' in response.data.decode('utf-8')
    
    def test_update_product_with_nan_quantity(self, client):
        """
        在庫更新時にNaNを送信した場合、エラーメッセージが表示されることを確認。
        """
        # まず商品を追加
        client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '10',
            'price': '1000'
        })
        
        # NaNで更新を試みる
        response = client.post('/products/1/update', data={
            'action': '入庫',
            'quantity': 'nan'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
        assert 'NaN' in response.data.decode('utf-8')
    
    def test_update_product_with_negative_quantity(self, client):
        """
        在庫更新時に負の数量を送信した場合、エラーメッセージが表示されることを確認。
        """
        # まず商品を追加
        client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '10',
            'price': '1000'
        })
        
        # 負の数量で更新を試みる
        response = client.post('/products/1/update', data={
            'action': '入庫',
            'quantity': '-5'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '入力エラー' in response.data.decode('utf-8')
        assert '0以上' in response.data.decode('utf-8')
    
    def test_update_product_with_valid_data(self, client):
        """
        在庫更新時に正常なデータを送信した場合、更新が成功することを確認。
        """
        # まず商品を追加
        client.post('/products/add', data={
            'name': 'テスト商品',
            'category': 'テストカテゴリ',
            'quantity': '10',
            'price': '1000'
        })
        
        # 正常な更新
        response = client.post('/products/1/update', data={
            'action': '入庫',
            'quantity': '5'
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert '処理が完了しました' in response.data.decode('utf-8')


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

# Made with Bob
