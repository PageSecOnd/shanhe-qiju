# 进度 · 2026-12-24

Phase 0 工程验收记录。十卷初纲 120 个候选章题，约 80 万字预算。正式章卡 0，真实史料、人物、事件和主张登记均为 0，正文 0 字，无已批准章节。未启动 Phase 1。v0.1.0 为工程里程碑，未发行或打标签。

环境、访问限制和样张见 [审计记录](docs/ENVIRONMENT.md)。初次检查识别 README 指向尚未创建的 HANDOFF.md，补齐后重跑。最终验收命令记录如下。

- python3 scripts/check.py 通过，8 类 Schema，0 条生产记录。
- python3 -m unittest discover -s tests -v 通过 12 项，含合成数据隔离、引用、风险来源、分期和主叙冲突。
- git diff --cached --check 通过。先检查暂存内容，再从本地索引导出干净副本复跑脚本与测试。

质量边界见 [数据约定](docs/DATA.md)。PDF 样张阻塞，EPUB 仅验证归档完整性。尚无历史事实审查结果。

远端初次提交 7d73bec8 的 34 份文件从 main 逐一读回，均与验收副本一致。另计初纲标题、章题和预算为 10、120、80 万。Actions 51386672442 在 checkout@v4 获取 64 位提交时三次报 couldn't find remote ref，后续步骤未运行。改为显式初始化对象格式并比对 HEAD，复跑结果以该修订的 Actions 记录为准。

修订 aab14eac 的 [Actions 51386921436](https://github.com/PageSecOnd/shanhe-qiju/actions/runs/51386921436) 已成功。逐步核对日志，确切检出、Python 3.12、联网安装依赖、结构检查和 12 项单元测试均通过。另在两个临时 Git 仓运行工作流检出片段，SHA-1 与 SHA-256 均核对 HEAD 成功。第二次通过连接器读回 main 全部 34 个文件，内容一致。

## 2026-12-24 · P1-01

以远端 main 的 29a3460b 为输入，确认 Actions 51387062974 成功，本地验证仓无待提交修改。第一卷完成 12 张 planned 章卡和 12 条章节登记，预算 80,000 汉字。卷一待 P1-R01 独立复核，其他九卷仍为初纲，v0.2.0 未验收。无新增真实史料、人物、事件、主张或正文。未检索任何拟查材料，涉案人员责任、证据可得性与合作方案条款均未作历史判定。

- python3 scripts/check.py 通过，8 类 Schema、12 条正式记录，全部是章节。
- python3 -m unittest discover -s tests -v 通过 12 项。
- python3 /tmp/p1-01-check.py 为本次临时对照检查。按二级标题切分 Markdown，依次与初纲标题和 JSON 比较章号、次序、卷号、标题、字数、时空、核心问题与回指。逐条检查 planned、事件和主张空表、15 个非空标目、三段叙事与三组检索词。12 章合计 80,000 字，36 段、36 组，初纲 10 位重点人物均出现。脚本不随仓库交付，复核请独立重算。出现姓名不代表覆盖深度达标。
- git diff --cached --check 通过。暂存清单仅两份规划及五份项目记录。干净索引副本复跑三项检查通过。

## 2026-12-24 · P1-R01

远端 main 为 5dac42340fe7a4e471ed302aa1ea63b85d0a1ccea40da253ac923ddc026b52b4，Actions 51389352538 成功。工作区无检出，HTTPS 克隆遇证书错误，按 D01 用连接器取回 36 份文件。排除环境自带的 .codex 后，本地 SHA-256 树与受审树 0f325c5ccb85e78f19f6f4e1533cf0cf357854e210ab828c7bb8fcd8071cc8e4 一致。git status -sb 和 git diff 干净，git log -3 --oneline 本地仅验证快照，远端最近三项另核为 5dac4234、29a3460b、aab14eac。

[报告](planning/reviews/01.md)退修，下一项 P1-01-FIX。原有 12 条计划登记不变，正文与真实研究登记无新增。外部核读仅限报告所列段落，未作史实认证。Phase 1 未验收。

- Python 3.12.16 虚拟环境复用已有锁定版本。python3 scripts/check.py 通过 8 类 Schema、12 条记录，python3 -m unittest discover -s tests -v 通过 12 项。
- 临时 python3 /tmp/review01.py 首次误把章号计入段号，限定叙事小节后重跑。12 个完整对象、初纲章题、15 标目、三段与三组检索逐章相符，34 条回指，80,000 字。脚本不入仓。
- git diff --cached --check 与六文件清单核对通过，干净索引副本复跑结构、单测与独立对照通过。

## 2026-12-24 · P1-01-FIX

远端输入 cdc5de85，Actions 51391961629 成功。补齐本地缺少的复核提交后，37 个文件逐份与远端核对一致。修订[卷一规划](planning/volume-outlines/01.md)及[章表](planning/chapters/01.json)，四项位置与未决问题见 [HANDOFF](HANDOFF.md)。原审查记录不变，等待独立复验。未新增正文、外部核读或真实研究记录，版本里程碑未推进。

- python3 scripts/check.py 通过 8 类 Schema、12 条登记。python3 -m unittest discover -s tests -v 通过 12 项。
- python3 /tmp/fix01.py 调用临时章卡对照脚本，按标题和标目逐章与初纲及 JSON 比较，并对比输入快照。12 章 80,000 字，36 段叙事、36 组检索、10 位重点人物、34 条回指。仅四项 question 及一项 scope 变化。原复核、初纲、卷二分工表逐字未变。脚本不入仓，复验需独立核算。
- git diff --cached --check 及七文件清单检查通过，干净索引副本复跑上述三项通过。检查结果不证明历史事实或解释成立。

## 2026-12-24 · P1-R01-RECHECK

远端 main 受验提交 738457862458117b017c1ebe97995c33cdd2ce0f179eaaf9b3e1e87647eac21d，Actions 51393362148 成功。按父链核 cdc5de85 与 5dac4234。依 D01 更新临时验证仓，三份快照树均与对应远端一致。git status -sb、git log -3 --oneline、git diff、git fsck --no-dangling 及跨版本差异检查完成。

[独立复验](planning/reviews/01-recheck.md)通过，F1–F4 关闭。仅交接 P1-02。卷一 12 章保持 planned，其他九卷仍为初纲。未新增史料核读、实体登记、正文或版本标签。Phase 1 未整体验收。

- Python 3.12 虚拟环境使用锁定依赖。首次截取 pip 输出触发管道关闭，重跑 python3 -m pip install -r requirements.txt --no-index 成功。
- 临时 python3 /tmp/recheck01.py 独立逐行解析，对比初稿登记与修订稿全部 11 键，核得 12 章、80,000 字、34 条回指、36 段叙事、36 组检索，只有四项 question 和一项 scope 变化。脚本不入仓。原审和卷界表无变化。
- python3 scripts/check.py 通过 8 类 Schema、12 条登记。python3 -m unittest discover -s tests -v 通过 12 项。git diff --cached --check 及六文件清单通过，干净索引导出副本复跑结构、单测和章卡对照通过。

## 2026-12-24 · P1-02

输入 main 22e133c6，Actions 51395037954 成功。同步本地复验快照后 38 份文件与远端相同。卷一复验通过，卷二 12 章已交独立复核队列。累计 24 条 planned、150,000 字预算，正文 0 字。本次未新增外部核读、史料或实体主张。余八卷为初纲，Phase 1 尚未验收。

- python3 scripts/check.py 通过 8 类 Schema、24 条记录。python3 -m unittest discover -s tests -v 通过 12 项。
- 临时 python3 /tmp/sq02.py 逐章按章首、15 个标目及回指重建 JSON，与卷二全部 132 个字段对照，核初纲章题和十位重点人物列名，36 段叙事、36 组检索、49 条回指含 3 条跨卷、卷二 70,000 字。脚本不入仓，复核须独立计算。未验证检索命中率或历史判断。
- git diff --cached --check 和七文件暂存清单通过。干净索引副本复跑以上三项通过。待审问题见 HANDOFF.md。

## 2026-12-26 · P1-R02

受审远端 main 为 71ae2f9ccf8a832a2d807e364a1a9b1839090db94a82da1605c5ab50033c1197，Actions 51396994119 成功，父提交 22e133c6。依 D01 更新本地验证快照，SHA-256 树 ae8a731e8f8530b1fa778fefb23bcb73b314bedc5133f5877d2d914b50a5275b 与远端相同。git status -sb、git log -3 --oneline、git diff、git fsck --no-dangling、跨版本差异检查完成。

[独立复核](planning/reviews/02.md)退修，四项阻塞待 P1-02-FIX。原卷一及卷二 24 条 planned 登记、150,000 字规划不变，正文零字，未新增正式史料、事件、人物或主张。外核实际访问及边界见报告 A–F；Phase 1 未验收。

- 临时 python3 /tmp/r02.py 独立逐章重建登记并比较 132 键、章序、初纲题名、15 标目、36 段叙事、36 组检索、十位重点人物和 49 条回指（含 3 条跨卷），70,000 字。脚本不入仓。
- 首次沿用的临时虚拟环境路径已失效，系统 Python 3.12.16 检查通过。新建 /tmp/r02-venv 复用锁定依赖，python3 -m pip install -r requirements.txt --no-index 成功；python3 scripts/check.py 通过 8 类 Schema 和 24 条登记，python3 -m unittest discover -s tests -v 通过 12 项。
- git diff --cached --check 与六文件清单通过，干净索引副本复跑结构、单测与独立章卡对照通过。

## 2026-12-26 · P1-02-FIX

输入 main b911f3d4，Actions 51932588035 成功。同步本地原审快照后 41 份文件逐份与远端一致，git status、log、diff 及 fsck 检查完成。F1–F4 已修订，等待独立复验。修改位置、字段差异及余项见 [HANDOFF](HANDOFF.md)。累计 24 条 planned，150,000 字预算，正文零字。本次未新增外部核读或真实实体、事件及主张。Phase 1 尚未验收。

- Python 3.12.16 独立虚拟环境复用锁定依赖，python -m pip install -r requirements.txt --no-index 成功。python scripts/check.py 通过 8 类 Schema、24 项登记，python -m unittest discover -s tests -v 通过 12 项。
- 临时 python /tmp/sq02-fix-check.py 逐章对照改前快照、章卡、初纲与 JSON，拒重键，对照 132 个键值、15 标目及每章三步叙事。共 12 章、70,000 字、36 段叙事、36 组检索、十位重点人物、49 条回指（3 条跨卷），仅四项 question 和六项 scope 变化。原复核、卷一章卡及登记、卷一两份审查与初纲逐字不变。脚本不入仓，独立复验需重算。
- 七文件清单及 git diff --cached --check 通过，从干净索引副本复跑以上三项通过。测试只验证结构和一致性。

## 2026-12-26 · P1-R02-RECHECK

远端 main 输入 710acd61cd43e337bec396e7ae4a8b9eca566a50a71b16e7f1c3f1276ae92f1d，Actions 51934081033 成功。核父链 b911f3d4、71ae2f9c，三版验证快照与各自远端文件树相同。git status -sb、git log -3 --oneline、git diff、git fsck --no-dangling、跨版本差异检查完成。

[独立复验](planning/reviews/02-recheck.md)通过，F1–F4 关闭。仅交 P1-03。两卷 24 章均 planned，150,000 字预算，正文零字。未新增外部史料核读或正式研究实体，Phase 1 尚未验收。

- Python 3.12 独立虚拟环境复用锁定依赖，python -m pip install -r requirements.txt --no-index 成功。python scripts/check.py 通过 8 类 Schema、24 条登记；python -m unittest discover -s tests -v 通过 12 项。
- 临时 python /tmp/r02-recheck.py 独立解析并比较初稿与修订稿全部 132 键，核 12 章、70,000 字、49 条回指含 3 条跨卷、36 段叙事、36 组检索、十位初纲人物；确认仅四项 question 及六项 scope 变化。脚本不入仓。十八项内容另经人工复验，结构检查不证明历史事实。
- git diff --cached --check 与六文件暂存清单通过；原始规划、初纲、原审及卷一文件不变。干净索引副本复跑结构、单测和独立重算通过。

## 2026-12-26 · P1-ROLL / CH-0001 首轮研究

输入远端 main b066dc8abfa1feba57d591f8a1b2e73bf8e93d8bd31148837c1a68461f91bd15，Actions 51935204709 成功。按 D01 同步 P1-R02-RECHECK 六文件到本地临时验证仓，42 份正式文件逐份从该 SHA 读回与本地内容比较一致；git status -sb、git log -3、git diff 已检查。本地快照提交不作为正式远端历史。

所有者批准 D15；保留整体版本尺度与全部核查，改章级滚动依赖。本次完成简报、首轮发现及候选段落预核，验证未完成，见 [发现矩阵](research/notes/CH-0001/discovery.md)。共 13 个正式来源记录，9 个 passage_verified、2 个 metadata_verified、2 个 inaccessible，17 个可定位段落键；0 个全文通读，0 人物／事件／组织／任职／关系／主张，0 字正文。当前 24 个章登记，CH-0001 discovery，其余23项 planned；预算保持卷一 80,000 字（首章 4800）、卷二 70,000 字。两卷原规划及复核未改。P1-03 仍可规划但暂缓，无全书里程碑提升或标签。

本地 Python 3.12.16，已具既有验证依赖。网页检索与打开、FRUS、中山學術資料庫、夏威夷档案指南、大学出版社部分文本可访问；LOC 两项候选原页打开失败，港史 OCR 混行且二次访问失败。未下载全文、未购买材料、未绕过限制。未见同期上书原刊、收讫原件、可配对航次、家信，也未独立核任何主张。后续 W-CH-0001-VERIFY 优先追这些缺口，查证失败则收窄。

- python3 scripts/check.py 通过 8 类 Schema、37 条生产记录（24章+13来源）；python3 -m unittest discover -s tests -v 通过12项。
- 临时 Python 对照检查通过：原24条登记仅 CH-0001 stage 变动，12+12章和总预算保持不变；13来源按状态分布及段落非空规则一致，17段。结构检查不验证来源真伪、解释或独立性。
- 独立虚拟环境 /tmp/sq-roll-venv（复用系统已安装的锁定版本）执行 python -m pip install -r requirements.txt --no-index、结构检查与12项单测通过。12 文件暂存清单、git diff --cached --check、git fsck --no-dangling 通过。
- 从 git checkout-index 导出的干净暂存副本复跑结构和12项单测均通过。正式远端 SHA 与 CI 由发布后核对，下次恢复以 GitHub 对应事件记录为准。

## 2026-12-26 · W-CH-0001-VERIFY

远端 main 输入 89f428f4b8078d8c9f2389dfc90d677269afb15f060c9b8f03e152a1bfba6e41，Actions 51936279504 成功。按 D01 将47个远端文件与临时快照逐份比较一致，核 Git 状态、历史及差异。交付 [核验报告](research/notes/CH-0001/verification.md)、[访问日志](sources/access-log/2026-12-26-CH-0001-VERIFY.md)，登记首批13项本轮结果及7新增版本，14 passage_verified、4 metadata_verified、2 inaccessible，22段。0全文通读、0正式实体及主张、0字正文。首章进入 verification，限可读证据提取，其余23章不变。全书规划及卷一、二原审不改，卷三继续暂缓。

已打开上海图书馆引荐函局部影像、日本宣战日文转录与档案展页、Glick第10章、FRUS No.36、旅客清单转录；其余访问、异文与失访见报告、日志。未取得1894年同期刊面/收件、具体同航战讯、正式法律结局、早期宣言载本或家庭个案；无权限绕行、付费、全文入库。后续只按窄范围提取，欠证在提纲前补查或裁剪，未自行签核。

- 独立虚拟环境 /tmp/sq-verify-venv，python -m pip install -r requirements.txt --no-index 成功；python scripts/check.py：8类 Schema、44条生产记录（24章+20来源）；python -m unittest discover -s tests -v：12项通过。
- 临时 Python 对照基线：首章仅 stage 修改，24章150,000字、首章4800不变；首13 ID和17段原文不变，新增后20来源22段，状态与段落规则一致；两卷章卡、独立复验、初纲及首轮日志逐字不变。git fsck --no-dangling 通过。
- 九文件暂存清单与 git diff --cached --check 通过，从 git checkout-index 导出的干净暂存副本复跑结构检查、12单测均通过。正式远端 SHA 与 CI 由发布后核对，下次恢复以对应 GitHub push 事件记录为准。
