# 10 · Selecting a layer and token for the refusal direction

**拒答方向的层与位置选择**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#10) · Python 3.12 · Standard library · 标准库

第 6 层的消融分数最低，普通问题上的 KL 散度却达到 0.18，超过了预设的 0.10。删去这一行后，第 9 层还有两个位置可选。

Layer 6 gives the lowest ablation score. Its KL divergence on ordinary prompts is 0.18, above the limit of 0.10. Two positions at layer 9 remain in contention.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO best`。按消融分数从小到大选出最优合格元组，用层和位置打破平局，空集合返回 None。 将 `todo("best")` 替换为你的表达式。

Find `# TODO best` in `lab.py`. Return the eligible tuple with the smallest ablation score, breaking ties by layer and position. Return None for an empty set. Replace `todo("best")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

只允许最后一个位置时，结果如何改变？

What changes if only the final position is eligible?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
