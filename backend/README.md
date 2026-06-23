# Brewprint Backend

## Requirements

- uv

## Setup

```console
uv sync
```

## Checks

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
