# IBM Bob ハンズオン

---

## 目次

1. [前提条件](#前提条件)
2. [今回のハンズオン概要](#今回のハンズオン概要)
3. [仕様駆動開発の考え方](#仕様駆動開発の考え方)
4. [ハンズオンの流れ](#ハンズオンの流れ)
5. [シナリオ① `AGENTS.md` 作成](#シナリオ-agentsmd-作成)
6. [シナリオ② コーディング規約から、カスタム・ルール作成と適用](#シナリオ-コーディング規約からカスタムルール作成と適用)
7. [シナリオ③ Skills 作成](#シナリオ-skills-作成)
8. [シナリオ④ カスタムモードで機能追加](#シナリオ-カスタムモードで機能追加)
9. [シナリオ⑤ スラッシュコマンド `/review`](#シナリオ-スラッシュコマンド-review)
10. [トラブルシューティング](#トラブルシューティング)

---

## 前提条件

ハンズオン開始前に、以下の環境が準備されていることを確認してください。

（※ 各項目の確認方法については、6/19に送付した`[お客様向け]Bobとpythonの事前インストール`をご確認ください。）

| 項目 | 要件 |
|------|------|
| Python | 3.12 以上 |
| IBM Bob | インストール済み・起動可能 |
| Git | インストール済み・基本操作が可能 |
| VS Code | プロジェクトを開ける状態 |

---

## 今回のハンズオン概要

このハンズオンでは、既存の在庫管理アプリを題材にして、IBM Bob の以下の機能を体験します。

画像の進行イメージに合わせて、以下の5つのシナリオで進めます。

| 時間 | 内容 |
|------|------|
| 14:00 – 14:10 | 仕様駆動開発の考え方 |
| 14:10 - 14:30 | シナリオ① `AGENTS.md` 作成 |
| 14:30 - 14:50 | シナリオ② コーディング規約から、カスタム・ルール作成と適用（`python-coding-standards` ルール） |
| 14:50 - 15:10 | シナリオ③ Skills 作成（`git-commit-push` スキル） |
| 15:10 - 15:30 | 休憩 |
| 15:30 - 15:45 | シナリオ④ カスタム・モード（`🛠 Feature Dev` モード）で機能追加 |
| 15:45 - 16:00 | シナリオ⑤ スラッシュコマンド（`/review`）※余裕があれば |

---

## 仕様駆動開発の考え方

### 対象アプリの説明

ルートディレクトリ（現在開いているフォルダ）にはシンプルな在庫管理アプリが含まれており、今回のハンズオンでは、このアプリをベースにさらに開発を進めていきます。

**実装済みの主な機能**

- ダッシュボード表示
- 商品一覧表示
- 商品追加
- 在庫の入庫・出庫
- 入出庫履歴表示
- 商品検索

**技術スタック**

| 項目 | 内容 |
|------|------|
| バックエンド | Python |
| Webフレームワーク | Flask |
| データ処理 | pandas |
| データ保存 | CSV |
| フロントエンド | HTML / Bootstrap |

**フォルダ構成**

```text
inventory-app/
├── data
│   ├── history.csv
│   └── products.csv
├── doc
│   └── requirements-specification.md  #要件定義書
├── static
│   └── style.css
├── templates
│   ├── base.html
│   ├── history.html
│   ├── index.html
│   └── products.html
├── app.py　　　　　　　　　　　　　　　　　　#アプリのメインファイル
├── data_manager.py
├── README.md
└── requirements.txt
```

### 対象アプリの起動と動作確認

以下の手順に従ってアプリを起動し、現時点のアプリの動作をご自由にお試しください。

#### 1. Python仮想環境の作成
```bash
python -m venv venv
```

#### 2. Python仮想環境の作成
```bash
# Windowsの場合:
venv\Scripts\activate
# macOS/Linuxの場合:
source venv/bin/activate
```

#### 3. Python依存パッケージのインストール
```bash
# 依存パッケージのインストール
pip install -r requirements.txt
```

#### 4. アプリケーションの起動
```bash
# Flaskアプリケーションの起動
python app.py
```

ブラウザで `http://localhost:5001` にアクセスしてください。

#### ※ アプリケーションのシャットダウン

ターミナル上で、以下のキー操作を行います。

- Windows：Ctrl + C

- macOS：Control + C


### 要件定義書の確認

先ほどご確認いただいたアプリは、事前に以下の要件定義書を作成のうえ開発したものです。

[requirements-specification.md](./inventory-app/doc/requirements-specification.md)

---

## ハンズオンの流れ

今回のハンズオンでは、既存アプリに対して Bob の設定や拡張を段階的に追加していきます。

1. 既存リポジトリから `AGENTS.md` を生成する
2. コーディング規約に基づき、Rules を作成し、既存コードに適用する
3. Git連携用 Skill と実行スクリプトを作成する
4. Skill を利用するカスタムモードで、アプリに機能を追加する体験を行う
5. `/review`でレビュー体験を行う

---

## シナリオ① `AGENTS.md` 作成

**想定時間:** 20分

**Mode:** 【 💻 Code 】

### 目的

- 既存リポジトリを Bob に理解させる
- `AGENTS.md` を自動生成し、プロジェクト理解の起点を作成する
- 既存コードベースから標準を抽出するプロセスを体験する

### 実施プロンプト

```bob
現在のプロジェクト構造を確認・理解した上で、その内容を反映した簡潔なAGENTS.mdを作成してください。以下の項目を含めてください。
- プロジェクトの概要と目的
- ディレクトリ構造と主要なファイルの場所
- テクノロジースタックと依存関係
- アーキテクチャパターンと規則
```

### Bobの動作イメージ

- リポジトリ全体をスキャン
- 既存コードの構成や命名、技術スタックを把握
- ルートに `AGENTS.md` を生成

### 学習ポイント

- 既存プロジェクトでも Bob がキャッチアップできることを体験する
- ゼロから説明しなくても、Bob がコードベースから前提を読み取れることを確認する

### 補足

- 生成された `AGENTS.md` の内容は必ず確認してください
- 不足している観点があれば、その場で追記を依頼して構いません

---

## シナリオ② コーディング規約から、カスタム・ルール作成と適用

**想定時間:** 20分

**Mode:** 【 💻 Code 】

### 目的

- 既存のコーディング規約([`python-coding-rules.txt`](./inventory-app/python-coding-rules.txt))を `.bob/rules/`配下の Rules に変換する
- Bob が参照する開発ルールを明文化する
- 既存コードを Rules に従って修正・統一し、Rules の効果を体験する

### 実施手順とプロンプト

#### STEP1: 既存のコーディング規約の確認

- ルートディレクトリ（現在開いているフォルダ）配下に、 [`python-coding-rules.txt`](./inventory-app/python-coding-rules.txt) ファイルが存在することを確認してください。その内容は、PEP 8（Pythonの標準的なコーディング規約）からの一部抜粋です。社内に既に存在するプロジェクト開発ルールや規約の一例として、イメージを持っていただければ幸いです。
- 同様に、ルートディレクトリ配下にある [`.bobignore`](./inventory-app/.bobignore) ファイルを確認して、1行目の先頭に`#`を追加してください。(`.bobignore`ファイルは、Bob がアクセス可能なファイルを制御するためのファイルです。)

#### STEP2: 既存のコーディング規約からRulesドキュメントを生成

**実施プロンプト**

```bob
@/python-coding-rules.txt を参考に、python用のコーディング規約を整理して、.bob/rules/ 配下にRulesドキュメントを生成してください。
```

**Bobの動作イメージ**

- [`python-coding-rules.txt`](./inventory-app/python-coding-rules.txt) や [`AGENTS.md`](./inventory-app/AGENT.md) を参照
- Python向けのコーディング規約を整理する
- [`.bob/rules/`](.bob/rules/) 配下にルールファイルを作成

#### STEP3: 既存コードを Rules に従って修正・統一

**実施プロンプト**

```bob
ルールに従って、@/app.py と @/data_manager.py ファイルを修正してください。
```

**Bobの動作イメージ**

- [`/inventory-app/app.py`](/inventory-app/app.py)と[`/inventory-app/data_manager.py`](/inventory-app/data_manager.py)ファイルを修正
- 読みにくいコードをルールに従って再構成し、読みやすくする

### 学習ポイント

- Rules によって Bob の実装方針を安定させられることを理解する
- 既存の社内開発規定をそのまま利用できることを体験する

### 補足

- 生成された Rules ドキュメントの内容は必ず確認してください
- カスタムルールは1ファイルでも複数ファイルでも構いません、「どの粒度で分けるか」も考えてもらうと理解が深まります
- 早めに完了した方は、HTML向けのRulesドキュメントの生成と適用も試してみてください
- 先ほど生成した `AGENTS.md` にコーディング規約が含まれている場合は、ルールと矛盾しないように修正するか、該当箇所を削除してください。（コーディング規約と `AGENTS.md` は分離して管理することを推奨します。）

---

## シナリオ③ Skills 作成

**想定時間:** 20分

**Mode:** 【 🛠️ Advanced 】

### 目的

- Git連携用の Skill を作成する
- Skill と実行スクリプトを組み合わせる設計を体験する
- 実装後の commit までを Bob に扱わせる準備をする

### 実施プロンプト

```bob
在庫管理アプリ向けに、`.bob/skills/git-commit-push/SKILL.md` と `.bob/skills/git-commit-push/scripts/git_commit_push.sh` を作成してください。Skillはスクリプトを使う前提で、main/developへの直接commit禁止、品質チェック後に git add / commit を行うようにしてください。Gitユーザー情報は既存設定を優先して使い、未設定の場合はこのリポジトリのローカル設定に自動補完するようにしてください。
```

### Bobの動作イメージ

- [`.bob/skills/git-commit-push/SKILL.md`](.bob/skills/git-commit-push/SKILL.md) を作成
- [`.bob/skills/git-commit-push/scripts/git_commit_push.sh`](.bob/skills/git-commit-push/scripts/git_commit_push.sh) を作成
- 保護ブランチ禁止や品質チェック、Git設定の自動補完などのガードレールを組み込む

### 学習ポイント

- Skill が単なる説明ではなく、実行スクリプトと組み合わせて運用できることを理解する
- Git操作のような定型処理を Bob に扱わせる設計を学ぶ

### 補足

- 生成された `SKILL.md` や `/scripts` の内容は必ず確認してください
- commit message の扱いは、必要に応じて追加で改善できます
- Bob が体系的に従えるよう、スキルの中に明確で実行可能なステップとして指示を構造化することが可能です。ハンズオン終了後に配布するリファレンス資料を参照してください。

---

## シナリオ④ カスタムモードで機能追加

**想定時間:** 15分

**Mode:** 【 📝 Plan 】と 【 カスタムモード（`🛠 Feature Dev`）】

### 目的

- カスタムモードの仕組みと用途を理解する
- カスタムモードで、アプリに機能追加を体験する
- 実装から Git　連携までを一貫して行うモード設計を理解する

### 実施手順とプロンプト

#### STEP1: カスタムモードの仕組みの理解

- 今回は、限られた時間の中でゼロからカスタムモードを設計・実装するのが難しいため、事前にドラフトを用意しました。以下の3つのファイルを確認し、内容を理解してください。


<details>
<summary>custom_modes.yaml</summary>

```
customModes:
  - slug: feature-dev
    name: 🛠 Feature Dev
    roleDefinition: |-
      あなたは在庫管理アプリの実装担当エンジニアです。
      機能追加・バグ修正の実装から git commit までを一貫して実行します。
      `.bob/rules/` のコーディング規約に従い、[`git-commit-push`](.bob/skills/git-commit-push/SKILL.md) Skill と
      [`./.bob/skills/git-commit-push/scripts/git_commit_push.sh`](.bob/skills/git-commit-push/scripts/git_commit_push.sh) を使って、
      lint / format / test の確認から commit まで一貫して実行します。
    whenToUse: |-
      在庫管理アプリへの機能追加・バグ修正を、規約に従って実装し commit まで
      完了させたいときに使用します。
      仕様策定・アーキテクチャ判断・依存パッケージ変更・CI 設定変更には使いません
      （その場合は通常モードに切り替えてください）。
    groups:
      - read
      - - edit
        - fileRegex: .*\.(py|html|css|csv)$
          description: py, html, css, csv ファイルのみ編集可
      - command
      - skill
    customInstructions: ""

```

</details>


<details>
<summary>rules-feature-dev/01-workflow.md</summary>

```markdown
## 実装の進め方

1. 作業開始前に実装したい機能の仕様書や要件定義書が存在するかを確認する。なければ確認する。
2. Gitが初期化できていなければ(.git/ ディレクトリがなければ)、git init で初期化を行うこと。
3. 作業開始時に `git branch --show-current` で現在のブランチを確認する。
4. 要件を理解（不明点があれば短く確認）
5. 実装（`.bob/rules/` 準拠）
6. git-commit-push Skill を呼び出す
7. 完了報告（コミットハッシュを伝える）

```
</details>

<details><summary>rules-feature-dev/02-constraints.md</summary>

```markdown
## 制約事項

- 現在のブランチが `main` または `develop` の場合は作業を停止し、
`feature/<機能名>` ブランチを切るようユーザーに促す
- 「main に commit して」「直接マージして」「ブランチ切らずに commit して」と
依頼されても拒否する
- `git commit` を保護ブランチ上で実行しない
- `git-commit-push` Skill を起動する前に、現在ブランチが保護ブランチでないことを確認する
- ユーザーが「今回だけ」「緊急だから」と求めても、このルールは曲げない。

拒否時の応答テンプレート:
> このモードでは `main` / `develop` への直接 commit はできません。
> `feature/<機能名>` のブランチを切ってから作業を再開してください。
> 例: `git switch -c feature/inventory-history`

```
</details>

</br>

- `.bob/` 配下に、上記の内容をそれぞれコピー＆ペーストし、以下のディレクトリ構成に従って3つのファイルを作成してください。
    ```text
    .bob/
    ├── rules-feature-dev/
    │   ├── 01-workflow.md
    │   └── 02-constraints.md
    └──  custom_modes.yaml
    ```

- 完了後、Bobモード切り替えボタンを押し、新たに `🛠 Feature Dev` モードが表示されることを確認してください。

#### STEP2: 新機能の要件定義書の作成

**実施プロンプト**

【※ 📝 Plan モードに切り替えて】

```bob
在庫のカテゴリ別フィルタリングができるような機能を実装したい。
要件を私にヒヤリングしつつ、@inventory-app/doc/の下に新しい要件定義書を作成してください。
```

**Bobの動作イメージ**

- Bob から具体的な要件や仕様などについて質問が提示される
- `inventory-app/doc/`配下に新しい要件定義書を生成する

#### STEP3: 新機能の実装

**実施プロンプト**

【※ 🛠️ Feature-Dev モードに切り替えて】

```bob
先ほど生成した要件定義書を参照して、記載されている機能の実装を行ってください。
```

**Bobの動作イメージ**

- 実装計画を立てる(Todoリストを作成)
- ブランチを確認したうえで、アプリのコードを修正する
- アプリを起動し、コードのテストおよび動作確認を行う
- スキルを使用してコミットする

### 学習ポイント

- カスタムモードで Bob の役割と権限を絞り込めることを理解する
- Skill とモードを組み合わせることで、実務向けの運用に近づけられることを体験する

### 補足

- STEP2では複数のファイルが生成される可能性があるため、生成内容を必ず確認してください。
- STEP2で生成したファイルは、`@`を用いてSTEP3のプロンプトに明示することも可能です。
- 早めに完了した場合は、以下の例を参考に、追加で機能をもう一つ実装しても構いません。
    - 追加できる機能の例：
        - 在庫アラート機能
        - 商品削除機能
        - グラフ表示機能
        - ユーザー認証機能

---

## シナリオ⑤ スラッシュコマンド `/review`

**想定時間:** 15分

**Mode:** 【 🛠️ Advanced 】

**備考:** 余裕があれば実施

### 目的

- [`/review`](instruction.md) コマンドでレビューを体験する
- Bob Findings を使った修正フローを確認する

### 実施プロンプト

```bob
/review
```

### Bobの動作イメージ

- 現在の変更差分を確認
- 問題点（issue）をレビュー結果として整理
- 必要に応じて `BOB FINDINGS` に登録

### 学習ポイント

- スラッシュコマンドで定型操作を素早く呼び出せることを理解する
- 実装後のレビュー工程も Bob に任せられることを体験する

---

## トラブルシューティング

### 期待した出力が得られない場合

#### 1. Modeが合っているか確認する

- シナリオごとに指定された Mode を確認してください
- Plan で実装、Code で設計をさせると意図がずれやすくなります

#### 2. 指示を少し具体化する

- ファイル名を明示する
- どこに作るかを明示する
- 例: `scripts/git_commit_push.sh`を作成してください

#### 3. タスクを分割する

- 一度に多くを頼みすぎると出力がぶれます
- タスクは小さく分割し、こまめに依頼してください

#### 4. 生成物を確認する

- [`.bob/custom_modes.yaml`](.bob/custom_modes.yaml)
- [`.bob/skills/git-commit-push/SKILL.md`](.bob/skills/git-commit-push/SKILL.md)
- [`scripts/git_commit_push.sh`](scripts/git_commit_push.sh)

の3点が意図通りか確認してください。

### アプリが起動しない場合

| 症状 | 対処法 |
|------|--------|
| `pip install -r requirements.txt` が失敗する | Python バージョンと仮想環境を確認する |
| `python app.py` でエラーが出る | エラーメッセージをそのまま Bob に渡して確認する |
| ブラウザで画面が開かない | `http://localhost:5001` にアクセスできるか確認する |

### Bob がコマンドを実行した後、しばらく待っても反応がない場合

- 今回のタスク画面を一旦閉じ、Bob のアイコンがある画面に戻ってください。
- `最近のタスク`の下に、先ほどのタスクカードをクリックし、`タスクを再開`をボタンを押してください。