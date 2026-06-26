#!/bin/bash

# Git Commit & Push スクリプト
# 在庫管理アプリ用の安全なコミット・プッシュ処理

set -e  # エラー時に即座に終了

# カラー定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ログ関数
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 使用方法を表示
show_usage() {
    cat << EOF
使用方法: $0 [オプション] <コミットメッセージ>

オプション:
    -h, --help              このヘルプを表示
    -n, --no-push          コミットのみ実行（プッシュしない）
    -f, --force            品質チェックをスキップ
    -b, --branch <name>    指定したブランチにプッシュ

例:
    $0 "feat: 商品追加機能を実装"
    $0 -n "fix: 在庫更新のバグ修正"
    $0 -b feature/new-ui "style: UIを改善"

EOF
}

# 引数解析
NO_PUSH=false
FORCE=false
TARGET_BRANCH=""
COMMIT_MESSAGE=""

while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            show_usage
            exit 0
            ;;
        -n|--no-push)
            NO_PUSH=true
            shift
            ;;
        -f|--force)
            FORCE=true
            shift
            ;;
        -b|--branch)
            TARGET_BRANCH="$2"
            shift 2
            ;;
        *)
            COMMIT_MESSAGE="$1"
            shift
            ;;
    esac
done

# コミットメッセージの確認
if [ -z "$COMMIT_MESSAGE" ]; then
    log_error "コミットメッセージが指定されていません"
    show_usage
    exit 1
fi

# Gitリポジトリの確認
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    log_error "Gitリポジトリではありません"
    exit 1
fi

# 現在のブランチを取得
CURRENT_BRANCH=$(git branch --show-current)
log_info "現在のブランチ: $CURRENT_BRANCH"

# main/developブランチへの直接コミット禁止
if [[ "$CURRENT_BRANCH" == "main" || "$CURRENT_BRANCH" == "develop" ]]; then
    log_error "main/developブランチへの直接コミットは禁止されています"
    log_info "フィーチャーブランチを作成してください: git checkout -b feature/your-feature"
    exit 1
fi

# Gitユーザー情報の確認と設定
check_git_config() {
    local config_name=$1
    local config_value=$(git config --get $config_name 2>/dev/null || echo "")
    
    if [ -z "$config_value" ]; then
        return 1
    fi
    return 0
}

# Gitユーザー情報の自動設定
setup_git_user() {
    log_info "Gitユーザー情報を確認中..."
    
    # グローバル設定を確認
    GLOBAL_NAME=$(git config --global user.name 2>/dev/null || echo "")
    GLOBAL_EMAIL=$(git config --global user.email 2>/dev/null || echo "")
    
    # ローカル設定を確認
    LOCAL_NAME=$(git config --local user.name 2>/dev/null || echo "")
    LOCAL_EMAIL=$(git config --local user.email 2>/dev/null || echo "")
    
    # ユーザー名の設定
    if [ -z "$LOCAL_NAME" ]; then
        if [ -n "$GLOBAL_NAME" ]; then
            log_info "グローバル設定のユーザー名を使用: $GLOBAL_NAME"
        else
            log_warning "Gitユーザー名が未設定です"
            read -p "ユーザー名を入力してください: " INPUT_NAME
            git config --local user.name "$INPUT_NAME"
            log_success "ローカル設定にユーザー名を設定: $INPUT_NAME"
        fi
    else
        log_info "ローカル設定のユーザー名を使用: $LOCAL_NAME"
    fi
    
    # メールアドレスの設定
    if [ -z "$LOCAL_EMAIL" ]; then
        if [ -n "$GLOBAL_EMAIL" ]; then
            log_info "グローバル設定のメールアドレスを使用: $GLOBAL_EMAIL"
        else
            log_warning "Gitメールアドレスが未設定です"
            read -p "メールアドレスを入力してください: " INPUT_EMAIL
            git config --local user.email "$INPUT_EMAIL"
            log_success "ローカル設定にメールアドレスを設定: $INPUT_EMAIL"
        fi
    else
        log_info "ローカル設定のメールアドレスを使用: $LOCAL_EMAIL"
    fi
}

# Gitユーザー情報の設定
setup_git_user

# 変更ファイルの確認
CHANGED_FILES=$(git status --porcelain)
if [ -z "$CHANGED_FILES" ]; then
    log_warning "コミットする変更がありません"
    exit 0
fi

log_info "変更されたファイル:"
echo "$CHANGED_FILES"

# 品質チェック
if [ "$FORCE" = false ]; then
    log_info "品質チェックを実行中..."
    
    # Pythonファイルの構文チェック
    PYTHON_FILES=$(git diff --cached --name-only --diff-filter=ACM | grep '\.py$' || true)
    if [ -n "$PYTHON_FILES" ]; then
        log_info "Pythonファイルの構文チェック..."
        for file in $PYTHON_FILES; do
            if [ -f "$file" ]; then
                python -m py_compile "$file" 2>/dev/null || {
                    log_error "構文エラー: $file"
                    exit 1
                }
            fi
        done
        log_success "Pythonファイルの構文チェック完了"
    fi
    
    # CSVファイルの確認
    CSV_FILES=$(git diff --cached --name-only --diff-filter=ACM | grep '\.csv$' || true)
    if [ -n "$CSV_FILES" ]; then
        log_warning "CSVファイルが変更されています。データファイルのコミットは慎重に行ってください。"
        read -p "続行しますか？ (y/N): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            log_info "コミットをキャンセルしました"
            exit 0
        fi
    fi
    
    log_success "品質チェック完了"
else
    log_warning "品質チェックをスキップしました"
fi

# ステージングされていないファイルを追加
log_info "変更をステージング中..."
git add -A

# コミット実行
log_info "コミットを実行中..."
git commit -m "$COMMIT_MESSAGE"
COMMIT_HASH=$(git rev-parse --short HEAD)
log_success "コミット完了: $COMMIT_HASH"

# プッシュ処理
if [ "$NO_PUSH" = false ]; then
    # プッシュ先のブランチを決定
    if [ -n "$TARGET_BRANCH" ]; then
        PUSH_BRANCH="$TARGET_BRANCH"
    else
        PUSH_BRANCH="$CURRENT_BRANCH"
    fi
    
    log_info "リモートにプッシュ中: origin/$PUSH_BRANCH"
    
    # リモートブランチの存在確認
    if git ls-remote --heads origin "$PUSH_BRANCH" | grep -q "$PUSH_BRANCH"; then
        # 既存ブランチにプッシュ
        git push origin "$PUSH_BRANCH"
    else
        # 新規ブランチとしてプッシュ
        log_info "新規ブランチとしてプッシュします"
        git push -u origin "$PUSH_BRANCH"
    fi
    
    log_success "プッシュ完了: origin/$PUSH_BRANCH"
else
    log_info "プッシュはスキップされました（-n オプション）"
fi

# 完了メッセージ
echo ""
log_success "==================================="
log_success "Git操作が正常に完了しました"
log_success "==================================="
echo ""
log_info "コミット: $COMMIT_HASH"
log_info "ブランチ: $CURRENT_BRANCH"
log_info "メッセージ: $COMMIT_MESSAGE"

exit 0

# Made with Bob
