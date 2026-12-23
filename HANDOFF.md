# 交接 · G0 → P1-01

正式基线是 PageSecOnd/shanhe-qiju 的 main。重新检出远端或在其最新提交上工作，勿推送审计时临时初始化的本地历史。先按 AGENTS.md 恢复，确认 Git 状态、变更与 TASKS 当前实例。阅读 planning/book-outline.md 的主叙规则及卷一、二、五，docs/DATA.md 和 schemas/chapter.json。

## 下一会话可直接执行

仅做 P1-01。为《革命者的时代》编制约十二张详细章卡，写 planning/volume-outlines/01.md 和 planning/chapters/01.json。按顺序分配 CH-0001 起的永久 ID。每章列核心问题、时空起讫、拟写人物和事件、权力与社会线索、拟查资料类型及中英异名检索方向、竞争解释、证据风险、不写范围、跨卷接口与目标字数。总预算约八万字。说明宋教仁案归责边界及改组与黄埔的交界。未登记实体不要填伪 ID，stage 用 planned。不得撰写正文或将拟查材料当作已读。

两份文件逐章核对 ID、卷序、标题与预算，检查范围缺口及重复。运行 README 两条验证命令和 git diff --cached --check，按 AGENTS 更新记录。完成后交独立 P1-R01 复核。若基线变动先协调编号，若材料不足只列检索问题。需要大改范围时记入 DECISIONS 待批。

## 已知限制

无真实登记或已核历史判断。测试夹具全虚构。远程文献可用性须逐次验证。PDF、EPUB 合规及 CI 条件见 docs/ENVIRONMENT.md，均不阻塞章卡。中断时写明已完成章号、剩余项和最后一次检查。

核对当前提交的 Actions 状态，勿把首次检出失败当作测试失败。远端使用 64 位提交 ID，手工初始化 Git 时注意对象格式。

已验证的远端基线 aab14eac，Actions 51386921436 通过，详见 PROGRESS.md。
