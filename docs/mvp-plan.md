# Brewprint MVP 実装計画

## 目的

最初の MVP では、コーヒーの抽出レシピを記録し、一覧・詳細・編集・削除できる状態を目指す。

実装は小さく始め、将来的な機能追加に備えつつ、現時点では Recipe の基本 CRUD に集中する。

## Recipe の最小仕様

Recipe は以下の項目を持つ。

- `id`: レシピを識別する ID
- `bean_name`: 豆名
- `dose_g`: 粉の量。単位はグラム
- `grind_size`: 挽き目
- `memo`: メモ
- `created_at`: 作成日時

初期仕様では、`bean_name` と `dose_g` は必須とする。`grind_size` と `memo` は任意入力として扱う。`created_at` はユーザー入力ではなく、作成時に自動設定する。

### 初期バリデーション方針

- `dose_g` は小数を許可する。
- `grind_size` は自由入力とする。
- `memo` は最大 1000 文字とする。

## 画面構成

最初に作る画面は以下の 4 つに絞る。

- `/recipes`: レシピ一覧
- `/recipes/new`: レシピ新規作成
- `/recipes/:id`: レシピ詳細
- `/recipes/:id/edit`: レシピ編集

トップページを作る場合も、まずはレシピ一覧へ自然に進める構成にする。

## API 設計

Recipe API は以下の REST API から始める。

```txt
GET    /recipes
POST   /recipes
GET    /recipes/{recipe_id}
PATCH  /recipes/{recipe_id}
DELETE /recipes/{recipe_id}
```

### API の基本方針

- リクエストとレスポンスには明示的なスキーマを用意する。
- 作成時は `bean_name` と `dose_g` を必須にする。
- 更新時は部分更新を許可する。
- 存在しない `recipe_id` への取得・更新・削除は 404 とする。
- 削除後は同じ `recipe_id` で取得できない状態にする。

## バックエンド実装手順

1. `backend/` に FastAPI プロジェクトの最小構成を作る。
2. `Recipe` のモデルとスキーマを定義する。
3. Recipe 用のルートを作成する。
4. 一時的な永続化、または SQLite による永続化を用意する。
5. SQLModel を使う場合は、将来的に PostgreSQL へ移しやすい設定にする。
6. CRUD API を実装する。
7. API の基本動作テストを追加する。

最初の構成例:

```txt
backend/
  app/
    main.py
    models.py
    schemas.py
    routes/
      recipes.py
    db.py
  tests/
    test_recipes.py
```

## フロントエンド実装手順

1. `frontend/` に Vite + React + TypeScript の最小構成を作る。
2. Recipe API にアクセスする小さな API レイヤーを作る。
3. レシピ一覧画面を作る。
4. レシピ新規作成フォームを作る。
5. レシピ詳細画面を作る。
6. レシピ編集フォームを作る。
7. 削除操作を追加する。
8. 入力エラーや通信エラーの最小表示を整える。

API 呼び出しは各コンポーネントへ直接散らさず、`src/api/recipes.ts` のような場所にまとめる。

## 確認シナリオ

MVP の動作確認では、最低限以下を確認する。

1. レシピを作成できる。
2. 作成したレシピが一覧に表示される。
3. 一覧から詳細を開ける。
4. レシピを編集できる。
5. レシピを削除できる。
6. 削除したレシピは詳細取得できない。
7. ページを再読み込みしても保存済みレシピが残っている。

## 後回しにすること

以下は MVP では実装しない。

- 認証
- 複数ユーザー対応
- コーヒー豆の在庫管理
- 湯量、湯温、抽出時間
- 味覚ログ
- レシピ提案
- 管理画面
- 複雑な検索・フィルタ

## 技術方針

- 参考アーキテクチャとして `fastapi/full-stack-fastapi-template` を参照する。
- ただし、テンプレートを機械的にコピーせず、Brewprint の現在の規模に合わせて小さく実装する。
- バックエンドは FastAPI、SQLModel、Pydantic を基本方針にする。
- フロントエンドは React、TypeScript、Vite を基本方針にする。
- 初期永続化は SQLite で始める。
- Docker Compose と PostgreSQL は、バックエンド・フロントエンド・DB をまとめて動かす段階で整える。

## 決定済みのこと

実装前の未決事項は、MVP では以下の方針にする。

- `dose_g` は小数を許可する。
- `grind_size` は自由入力にする。
- `memo` の最大文字数は 1000 文字にする。
- 初期永続化は SQLite で始める。
