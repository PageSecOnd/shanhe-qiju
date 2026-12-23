# 进度 · 2026-12-24

Phase 0 工程验收记录。十卷初纲 120 个候选章题，约 80 万字预算。正式章卡 0，真实史料、人物、事件和主张登记均为 0，正文 0 字，无已批准章节。未启动 Phase 1。v0.1.0 为工程里程碑，未发行或打标签。

环境、访问限制和样张见 [审计记录](docs/ENVIRONMENT.md)。初次检查识别 README 指向尚未创建的 HANDOFF.md，补齐后重跑。最终验收命令记录如下。

- python3 scripts/check.py 通过，8 类 Schema，0 条生产记录。
- python3 -m unittest discover -s tests -v 通过 12 项，含合成数据隔离、引用、风险来源、分期和主叙冲突。
- git diff --cached --check 通过。先检查暂存内容，再从本地索引导出干净副本复跑脚本与测试。

质量边界见 [数据约定](docs/DATA.md)。PDF 样张阻塞，EPUB 仅验证归档完整性。尚无历史事实审查结果。

远端初次提交 7d73bec8 的 34 份文件从 main 逐一读回，均与验收副本一致。另计初纲标题、章题和预算为 10、120、80 万。Actions 51386672442 在 checkout@v4 获取 64 位提交时三次报 couldn't find remote ref，后续步骤未运行。改为显式初始化对象格式并比对 HEAD，复跑结果以该修订的 Actions 记录为准。

修订 aab14eac 的 [Actions 51386921436](https://github.com/PageSecOnd/shanhe-qiju/actions/runs/51386921436) 已成功。逐步核对日志，确切检出、Python 3.12、联网安装依赖、结构检查和 12 项单元测试均通过。另在两个临时 Git 仓运行工作流检出片段，SHA-1 与 SHA-256 均核对 HEAD 成功。第二次通过连接器读回 main 全部 34 个文件，内容一致。
