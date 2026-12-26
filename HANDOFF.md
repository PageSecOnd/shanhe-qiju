# 交接 · W-CH-0001-VERIFY → W-CH-0001-EXTRACT

按 AGENTS.md 恢复 PageSecOnd/shanhe-qiju main，核最新提交及对应 Actions；D01 不推送临时验证历史。本轮输入 89f428f4b8078d8c9f2389dfc90d677269afb15f060c9b8f03e152a1bfba6e41，原 CI 51936279504 成功。D15 为滚动路线依据，卷三仍暂缓。

## 本轮产物与状态

- 读 [简报](research/notes/CH-0001/brief.md)、[首轮发现](research/notes/CH-0001/discovery.md)、[核验报告](research/notes/CH-0001/verification.md)、[登记](sources/registry/CH-0001.json)、[本轮访问](sources/access-log/2026-12-26-CH-0001-VERIFY.md)、[待补查](research/notes/access-needed.md)。首13项均有本轮实际尝试/核读，增7项。14 passage_verified、4 metadata_verified、2 inaccessible，22段。无全文通读或史实签核。
- CH-0001 stage verification（窄范围）；其余23章 planned。卷一80,000、卷二70,000，首章4800预算保留。两卷原规划及复核保持不变；0正式实体、主张、正文和批准章。
- 014 上海图书馆引荐函局部影像，不能证李亲阅/收讫；015、016是待查异文，未见清晰同期刊面。017日文转录与010同官方宣战链；无同航目标战讯。018一月清单仅方法对照。019与007同书，转引Star与005关联，其法案未成法律说法待法令核对；020与005同外交官相邻记录。没有具体家庭汇款、家信或许可个案。

## 下一任务 W-CH-0001-EXTRACT（只做 Evidence Extraction）

1. 读取上述报告第四节的**准入清单**，逐项重新打开可读来源，输出 research/notes/CH-0001/evidence.md。每段标 SRC ID/P键、版本层次、精确定位、语境、转述/必要短引、译文、支持范围、反证、独立性、未证部分；遵守 [引用规范](docs/CITATION_STANDARD.md)、[核查程序](docs/FACT_CHECKING.md)、[工作流](docs/WORKFLOW.md)。012、015、016等元数据和失访项不得进入证据；018只作方法注。
2. 任何本轮失访的材料不能默认为可复核，记新增访问记录及状态。无证内容不得伪造。不得给主张 verified，不创建正文或以本任务替代独立抽审。
3. 明确后续 P2-P/P2-E 所需的身份消歧及唯一主章候选，但实体登记、主张登记须另行执行。若实读证据不足，可退回补查 W-CH-0001-VERIFY-SUPP；优先原刊及官署收讫、同航次消息、正式法规、同期通信/1929原载本、平民个案。无法补齐则按报告裁剪提纲；不可为4800字强行叙事。
4. 按 README 运行结构检查与全单测、章卡一致性/暂存检查。更新 TASKS、PROGRESS、CHANGELOG、HANDOFF，提交并核对应远端 CI。后续仍按 TASKS 的实体、主张、独立抽审、提纲、初稿顺序，无自签核。

停止于 evidence.md 与相应记录交付。不要执行第三卷、下一章、初稿或独立签核。
