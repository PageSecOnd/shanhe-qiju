# 山河棋局：国民党的百年兴衰与人物命运

Shanhe Qiju: The Kuomintang, Its People, and the Making of Modern China

本仓库存放简体中文非虚构书稿的研究、规划与审校记录。规划中的人名、事件名和问题不构成已核实的历史结论。公开仓库请勿提交私人资料、受限原件或无权转载的全文。

从 [项目约定](PROJECT_SPEC.md) 和 [十卷规划](planning/book-outline.md) 了解范围。接手任务先读 [操作入口](AGENTS.md) 和 [交接记录](HANDOFF.md)。[任务队列](TASKS.md) 给出下一步，[进度](PROGRESS.md) 记录实际验收。

## 本地检查

在根目录使用 Python 3.12 和独立虚拟环境运行

```sh
python3 -m pip install -r requirements.txt
python3 scripts/check.py
python3 -m unittest discover -s tests -v
```

结构化登记采用 UTF-8 JSON，规范见 [数据约定](docs/DATA.md)。唯一的演示数据放在 tests/fixtures，禁止进入出版管线。检查通过仅表示受检结构与部分逻辑一致。史料真伪、解释力度与引用是否切题需要逐项复核。
