# サードパーティライブラリ
from flask import Flask, render_template, request, redirect, url_for, flash

# ローカルモジュール
from data_manager import DataManager


app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# DataManagerのインスタンスを作成
data_manager = DataManager()


@app.route('/')
def index():
    """
    ダッシュボードを表示する。
    
    在庫サマリーと最近の履歴を表示する。
    
    Returns:
        str: レンダリングされたHTMLテンプレート
    """
    stats = data_manager.get_summary_stats()
    recent_history = data_manager.get_all_history()[:5]
    
    return render_template('index.html', stats=stats, recent_history=recent_history)


@app.route('/products')
def products():
    """
    商品管理画面を表示する。
    
    商品一覧を表示し、検索機能とカテゴリフィルタを提供する。
    
    Returns:
        str: レンダリングされたHTMLテンプレート
    """
    search_keyword = request.args.get('search', '').strip()
    category_filter = request.args.get('category', '').strip()
    
    if search_keyword:
        product_list = data_manager.search_products(search_keyword, category_filter)
    elif category_filter:
        product_list = data_manager.filter_products_by_category(category_filter)
    else:
        product_list = data_manager.get_all_products()
    
    categories = data_manager.get_categories()
    
    return render_template(
        'products.html',
        products=product_list,
        categories=categories,
        search_keyword=search_keyword,
        category_filter=category_filter
    )


@app.route('/products/add', methods=['POST'])
def add_product():
    """
    新規商品を追加する。
    
    フォームから商品情報を受け取り、データベースに追加する。
    
    Returns:
        Response: 商品管理画面へのリダイレクト
    """
    name = request.form.get('name')
    category = request.form.get('category')
    
    # 入力値の取得とバリデーション
    quantity_str = request.form.get('quantity', '0')
    price_str = request.form.get('price', '0')
    
    try:
        # NaNチェック（大文字小文字を区別しない）
        if quantity_str.lower().strip() == 'nan':
            raise ValueError("数量にNaNは使用できません")
        if price_str.lower().strip() == 'nan':
            raise ValueError("価格にNaNは使用できません")
        
        # 型変換
        quantity = int(quantity_str)
        price = float(price_str)
        
        # 追加のバリデーション
        if quantity < 0:
            raise ValueError("数量は0以上である必要があります")
        if price < 0:
            raise ValueError("価格は0以上である必要があります")
        
        # 商品追加処理
        if name and category:
            product_id = data_manager.add_product(name, category, quantity, price)
            flash(f'商品「{name}」を追加しました（ID: {product_id}）', 'success')
        else:
            flash('商品名とカテゴリは必須です', 'error')
            
    except ValueError as e:
        flash(f'入力エラー: {str(e)}', 'error')
    
    return redirect(url_for('products'))


@app.route('/products/<int:product_id>/update', methods=['POST'])
def update_product(product_id):
    """
    商品の在庫数を更新する。
    
    入庫または出庫処理を実行する。
    
    Args:
        product_id (int): 商品ID
    
    Returns:
        Response: 商品管理画面へのリダイレクト
    """
    action = request.form.get('action')
    quantity_str = request.form.get('quantity', '0')
    
    try:
        # NaNチェック（大文字小文字を区別しない）
        if quantity_str.lower().strip() == 'nan':
            raise ValueError("数量にNaNは使用できません")
        
        # 型変換
        quantity = int(quantity_str)
        
        # 追加のバリデーション
        if quantity < 0:
            raise ValueError("数量は0以上である必要があります")
        
        if action == '入庫':
            quantity_change = quantity
        elif action == '出庫':
            quantity_change = -quantity
        else:
            flash('無効な操作です', 'error')
            return redirect(url_for('products'))
        
        if data_manager.update_product_quantity(product_id, quantity_change, action):
            flash(f'{action}処理が完了しました', 'success')
        else:
            flash('在庫更新に失敗しました（在庫不足の可能性があります）', 'error')
            
    except ValueError as e:
        flash(f'入力エラー: {str(e)}', 'error')
    
    return redirect(url_for('products'))


@app.route('/history')
def history():
    """
    履歴管理画面を表示する。
    
    全履歴または特定商品の履歴を表示する。
    
    Returns:
        str: レンダリングされたHTMLテンプレート
    """
    product_id = request.args.get('product_id')
    
    if product_id:
        history_list = data_manager.get_product_history(int(product_id))
        product = data_manager.get_product_by_id(int(product_id))
        product_name = product['name'] if product else '不明'
    else:
        history_list = data_manager.get_all_history()
        product_name = None
    
    return render_template(
        'history.html',
        history=history_list,
        product_name=product_name
    )


@app.template_filter('format_currency')
def format_currency(value):
    """
    数値を通貨形式にフォーマットする。
    
    Args:
        value: フォーマットする数値
    
    Returns:
        str: フォーマットされた通貨文字列
    """
    return f'¥{value:,.0f}'


@app.template_filter('format_number')
def format_number(value):
    """
    数値をカンマ区切りにフォーマットする。
    
    Args:
        value: フォーマットする数値
    
    Returns:
        str: フォーマットされた数値文字列
    """
    return f'{value:,}'


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
