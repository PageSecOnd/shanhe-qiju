# 登记与检查契约

每类登记在下表目录按批建 UTF-8 JSON 文件，顶层为非空数组，每项对应 schemas/ 下同名 JSON Schema（2020-12）。未开始的集合允许目录不存在。测试样本为 tests/fixtures/synthetic.json，按类型封装八条虚构记录，不能复制入研究目录。所有样本保留 TEST 前缀。

|类型|目录|ID 前缀与用途|
|---|---|---|
|source|sources/registry/|SRC 版本和证据段|
|person|data/people/|PERSON 人名、字、原名、转写、教育、生卒与争议|
|organization|data/organizations/|ORG 机构及分期|
|event|data/events/|EVT 时间、地点与参与者|
|office|data/offices/|POST 人、机构、职务和任期|
|relationship|data/relationships/|REL 分期关系|
|claim|verification/claims/|CLM 命题、证据、反证及审核|
|chapter|planning/chapters/|CH 章节顺序、范围、主事件、回指与阶段|

ID 为大写前缀、半角连字符与永久编号。分配前全库检索，合并后不复用，移章只改 volume 和 order。日期用公历 YYYY、YYYY-MM、YYYY-MM-DD，未知用 null，原历法、换算依据及不确定性另记研究笔记。比较部分日期时仅拒绝确定倒置。任职与关系至少有一端日期，完全未知留在笔记。同一职务多次任职分行，机构改组须先核连续性。师生、上下级方向分别从教师、上级指向学生、下级，成员指向组织，亲属关系在 context 记方向。派系为时段性命题，保留证据争议。事件、关系、任职按 ID 反查人物，不复制履历。统一时间轴将从这些记录生成。

主张 author_task 和 reviewed_by 用不同任务 ID。review_report 指向 verification/ 下可读相对路径。controversy 表示仍有实质争议，解决后保留争议风险和处置报告。origin 是同源材料共享的证据链键，未判明用 null。风险和证据独立性由人复核。正文位置 manuscript/volume-NN/CH-编号.md，脚注格式见 [引用规范](CITATION_STANDARD.md)。

当前检查覆盖上述 JSON、Schema、ID、同章序、同事件多主章、日期与任期、可读证据段、正文引用三元组与脚注集合、常见待核标记、主要目录 Markdown 简单相对路径及工作流 YAML 的 jobs。尚不检查语义重复、锚点、网页、脚注逐句对应、缺失整章、未登记的正文事实、工作流运行权限和真正的独立复核。不得将程序放行解释为历史认证。
