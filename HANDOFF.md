# 交接 · P1-ROLL / CH-0001 → W-CH-0001-VERIFY

按 AGENTS.md 恢复 PageSecOnd/shanhe-qiju main，核最新提交及对应 Actions；按 D01 不推送临时验证历史。输入 b066dc8abfa1feba57d591f8a1b2e73bf8e93d8bd31148837c1a68461f91bd15（P1-R02-RECHECK），原 CI 51935204709 成功。所有者2026-12-26授权分卷滚动开发，D15 为路线依据。

## 当前进度及文件

- 卷一、二独立规划[复验一](planning/reviews/01-recheck.md)、[复验二](planning/reviews/02-recheck.md)通过；原审及章卡不动。24章预算150,000字，卷一80,000、卷二70,000。CH-0001 4800字预算，stage discovery；23章 planned。0字正文、0正式实体／主张、0批准章。
- [路线](ROADMAP.md)、[任务队列](TASKS.md)、[决策](DECISIONS.md)已改：v0.2–v0.5 全书目标保留，按章完成局部等效准备后可以写作，P1-03 暂缓非取消。
- [研究简报](research/notes/CH-0001/brief.md)、[首轮发现](research/notes/CH-0001/discovery.md)、[来源登记](sources/registry/CH-0001.json)、[访问记录](sources/access-log/2026-12-26-CH-0001.md)、[待补查](research/notes/access-needed.md)已落库。13个来源：9个 passage_verified（只查部分文本）、2个 metadata_verified、2个 inaccessible。未核原印本、扫描版面、官署签收或具体通航与私人收信；不得把段落核读当史实认证。
- 上书正文及编注、后出年谱、后出兴中会载本须区分：编注所称卷期/历法不是实际递交或李鸿章亲阅证明；宣言文字的载本链与1894原件不可混同。FRUS 清日外交文件仅支持相关官方消息来源及文件日期。美国公使函附报纸剪辑是关联来源链；华人职业与平等诉求不能外推全体侨民。具体汇款和家书仍缺。

## 下一任务仅 W-CH-0001-VERIFY

读上述文件、卷一 CH-0001 章卡及 [史料政策](docs/SOURCE_POLICY.md)、[核查程序](docs/FACT_CHECKING.md)、[引用规范](docs/CITATION_STANDARD.md)、[工作流](docs/WORKFLOW.md)。输出 research/notes/CH-0001/verification.md，新增分日访问日志，按实际证据更新来源注册（原 ID 不复用）。不要将首轮搜索结果或后出编注代作原件，不预设上书受挫导致转向。

1. Q1 查《萬國公報》69、70卷同期影像、标题、历法及实刊日期；追李鸿章官署递呈、收讫、引荐函、初稿/刊本，区分撰写、送达、刊印、阅读，缺记录留空。
2. Q2 在香港及檀香山同期报纸、海关/船期记录中取一个可核离到样本，对照战讯日期、刊出和转引。不能证实同航或实际阅读时限于传播条件。
3. Q3 追晚出回忆、1929年载本和不同解释原出处，检查先有关系与战讯传播的时间窗口。Q4 查中文决议、地方政府文件、许可、侨批及家信，区分个案和代表性。
4. 逐问题标示原件／复制／转录／翻译及来源链，主动反证；失败登记待人工补查。可按有充分证据的窄范围完成核验或留任务未结，但不得提高 confidence、编造页码及实体。若内容必须缩窄，明确哪些部分不得进入提纲。不得自行将任何历史主张签核为 verified。
5. 执行 README 两项检查、全部单测、暂存检查及与原章卡一致性检查。更新 TASKS、PROGRESS、CHANGELOG、HANDOFF；需要调整路线才写 DECISIONS。可审查提交及远端 CI 按 D01 核实。

停止条件：版本核验报告与记录交付后，交 W-CH-0001-EXTRACT 或补查同阶段；后续依 TASKS 完成实体、主张、章级独立抽审、提纲，方可动笔。不要自行进入初稿、独立签核、其他章或第三卷规划。
