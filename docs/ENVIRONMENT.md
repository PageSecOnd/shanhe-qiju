# Genesis 环境实测 · 2026-12-24（上海）

初始 pwd、ls -la、git status -sb、git remote -v、git log 显示工作区仅有 .codex 配置目录，无 .git、项目文件或仓库规范。GitHub 连接器列出同名公开仓库，默认 main，大小 0，分支检索为空。通过创建 README 建立首提交。未变更可见性。临时验证仓单独 git init -b main，连接器负责正式提交。

Git 2.56.1，Python 3.12.16，pip 26.3，Node 24.24.0，gh 2.46.0 未登录。jsonschema 4.26.0、PyYAML 6.0.3 已安装。python3 -m pip install --no-index -r requirements.txt 重新完整运行成功（首次截断管道出现 broken pipe）。未实测空环境联网安装。

网络存在域名策略。curl -I --max-time 5 对 github.com、pypi.org、history.state.gov 根页复测返回 200，早先短超时探测中有一次超时。响应仅证明该次请求有响应，不能推断可下载史料。git clone 经 HTTPS 失败，自签证书链未通过，未关闭验证。连接器能读取仓库和写 Git 对象。未获取任何研究文献。

Pandoc 3.1.11.1、latexmk 4.86、XeTeX 0.999996 可调用，fc-list 见 Noto Serif CJK SC。临时目录以“排版测试”作单行输入。

- pandoc smoke.md -o smoke.epub --metadata title=测试 和 unzip -t smoke.epub 成功。未找到 epubcheck，尚无 EPUB 标准合规结论。
- pandoc smoke.md -s -V CJKmainfont='Noto Serif CJK SC' -o smoke.tex 成功。latexmk -xelatex -halt-on-error smoke.tex 与最小 fontspec 样张均因找不到 xelatex.fmt 失败。kpsewhich 未定位 xeCJK.sty 和 fontspec.sty。后续 B-PDF 在完整 TeX 环境复测。
- actionlint 未找到。工作流使用 Python 3.12 和只读权限。本地仅解析 YAML 和运行对应检查，不据此宣称 Actions 服务已启用或远端通过。
