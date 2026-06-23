# Brewprint

Brewprint は、コーヒーの抽出レシピを記録し、より良い一杯に近づけるためのアプリケーションです。

最初のバージョンでは、抽出レシピの記録を中心に開発します。抽出器具、豆、挽き目、粉量、湯量、湯温、抽出時間、味の印象、メモなどを残し、次回以降の調整に活かせるようにします。

## コンセプト

Brewprint は、`brew` と `blueprint` を組み合わせた名前です。

レシピを保存し、結果を比較しながら、自分だけの抽出設計図を育てていくことを目的としています。

## 初期スコープ

- 抽出レシピの記録
- 保存したレシピの一覧表示
- レシピ詳細の表示
- レシピの編集・削除

## 将来的に追加したい機能

- 味覚ログ
- コーヒー豆の在庫管理
- 焙煎日や鮮度の管理
- カフェ巡りメモ
- 好みに合わせた抽出レシピの提案
- 複数ユーザー対応と認証機能

## 予定している技術スタック

- バックエンド: Python, FastAPI
- フロントエンド: React, TypeScript, Vite
- リポジトリ構成: `backend/` と `frontend/` を分けたモノレポ構成

## バックエンド開発

バックエンドは `backend/` 配下で管理します。

```console
cd backend
uv sync
```

チェックは以下で実行します。

```console
uv run ruff check .
uv run ruff format --check .
uv run ty check
uv run prek -C .. run --all-files
uv run prek -C .. validate-config .pre-commit-config.yaml
```

Git hook を有効化する場合は以下を実行します。

```console
uv run prek -C .. install
```

テスト作成後は以下も実行します。

```console
uv run pytest
uv run coverage run -m pytest
uv run coverage report
```

## ディレクトリ構成

```txt
brewprint/
  backend/
  frontend/
  README.md
```
