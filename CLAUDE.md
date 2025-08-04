# CLAUDE.md

このプロジェクトでコードを書く際は以下の規約に従ってください。

## 必須事項

### コード変更後のチェック

変更後は必ず以下を実行すること：

```bash
uv run pre-commit run --all-files
```

### 型ヒント

- すべての関数、メソッド、変数に型ヒントを記述すること
- モダンなPython記法を使用すること（Python 3.10+前提）

## 型ヒントの記法

### 使用すべき記法

```python
# 基本型
def process(name: str, count: int, active: bool) -> None: ...

# コンテナ型
items: list[str] = []
mapping: dict[str, int] = {}
coordinates: tuple[float, float] = (0.0, 0.0)
unique_items: set[int] = set()

# Union型（Optional含む）
result: str | None = None
value: int | str = 0
```

### 使用禁止の古い記法

```python
# ❌ 絶対に使わない
from typing import List, Dict, Tuple, Set, Optional, Union
items: List[str] = []
mapping: Dict[str, int] = {}
result: Optional[str] = None
value: Union[int, str] = 0
```

## 生成するコードの要件

- 型ヒントは必須
- `|` 記法を使用（`Union`、`Optional`は使わない）
- 組み込み型を使用（`typing`モジュールの大文字版は使わない）
- pre-commitチェックが通ることを前提とする
- 意味の薄いコメントは避ける
