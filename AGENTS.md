# 接手顺序

1. 依次读本文件、PROJECT_SPEC.md、ROADMAP.md、PROGRESS.md、HANDOFF.md。运行 git status -sb、git log -3 --oneline 和 git diff，保护已有修改。若无 Git 元数据，先确认目标仓库及基线。
2. 从 TASKS.md 选一个依赖已满足的工作单元。核对输入、交付路径、验收和禁区。按需读 docs/ 对应规范。Phase 0 禁写正文。
3. 研究先记访问状态，再提取可定位证据。测试数据只放 tests/fixtures。禁止杜撰、以摘要代原文、把规划当事实或自行签核重大主张。公开提交前排除隐私与受限内容。
4. 根目录执行 README 的检查与测试。记录失败、限制和未决问题。更新 TASKS、PROGRESS、CHANGELOG、HANDOFF，决策进 DECISIONS。交接写清下一任务和停止条件。
5. 复查 git diff --cached --check 和暂存清单，只提交本任务文件。资源不足先保存检查点。不得强推、擅改范围、删研究、付费或发布。
