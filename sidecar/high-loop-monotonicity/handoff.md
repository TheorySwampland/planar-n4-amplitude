# 四圈与五圈审阅稿交接

本文件供仓内恢复。匿名包的文件清单不含本文件。状态截至 2026 年 12 月 12 日 UTC，工作已交付，待 Owner 审阅。

## 恢复入口

* 稿件与配套证据锁定在本仓 `31d6d6fa73bb71c80029d6a6014d176b533cbc48` 的 `sidecar/high-loop-monotonicity/`，目录树对象 `8bd5add3cd635432dc2af89bcfa4a8cc51d58cf0`。本交接是后续单独提交，不改变匿名内容。
* [审阅入口](README.md) · [结论和证据映射](MAP.md) · [公开查重](priority.md) · [重现指南](reproduction.md) · [许可范围](NOTICE.md) · [编译核查](receipt.json)。
* [中文论文](output/pdf/paper-zh.pdf) 28 页，[英文论文](output/pdf/paper-en.pdf) 31 页，[中文说明](output/pdf/significance-zh.pdf)与[英文说明](output/pdf/significance-en.pdf)各 2 页。四份 PDF 均已提交。96 个标签、66 个编号公式、16 条文献相符，共源选择分支核对 354 处、行内公式 1,196 处，无日志警告、缺字、溢出、悬空引文或识别性元数据。长稿未逐页目检。
* 匿名包由提交中 [SHA256SUMS](SHA256SUMS) 的 131 个目标与清单本身组成，共 132 个文件。清单 SHA-256 为 `c40a9f26aa4b8708b74c504288ed7bf1f0531837b8569d5f898e9ee59a63753b`。本地 `output/review.zip` 为派生文件，SHA-256 为 `8443d6151e7a13f897a53ad5fcabe3c6d25482304bec2c12b9a5d13597993596`。无需保留压缩包的重复 Git 对象。换压缩库后以逐文件散列为准。
* 在本目录执行 `uv run --no-project python -B script/bundle.py --create` 即可按白名单重新生成匿名包。解压后的五条离线检查已通过，另在仅有 TeX Live 标准宏包的环境逐份编译成功。新排版后如需重建清单，先更新对应页数、收据和文档描述。匿名件不要带入本文件、`.aux` 或 `tmp`。

## 单语输出

`paper-en.tex`、`paper-zh.tex` 引入 `format.tex` 与 `article/main.tex`，后者逐节引入正文和文献。`significance-en.tex`、`significance-zh.tex` 引入 `format.tex` 与 `significance.tex`，并定义 `\BriefEdition`。中文入口预定义 `\ChineseEdition`。`\bi{英文}{中文}` 只选对应语种，四份 PDF 都是单语。宏还有 `\docname`、`\doclabel`、`\shortname`、`\sect`、`\lem`、`\thm`、`\QEDref` 等，通过同一 `\bi` 控制标题、交叉引用和 PDF 元数据。`\LineRows` 在 `article/line-table.tex` 中定义，为两版共用数字。若另行拆分 TeX，须按平衡花括号读取参数，保留数学环境和英文文献原题。原目录无需重复拆分。

本机仍按指定独占锁逐份编译，每次只调用一份 `latexmk`，不嵌套。读者版重现指南给出通用命令，不携带机器路径。

## 固定版本

* 控制登记 `research-task/problem/six-point-monotonicity-38/status.toml` 在 `063f64aef832494a4da23541ce842b4fe9bf62ee` 仍是历史 Partial 摘要。没有改写登记。实际公开题面为 `CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang` 在 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` 的第 38 题，Git blob `5902f6ecf8178349c10d0f7ebd1054036e2d03c1`，与缓存 `24f1092a125a9e933aeaad91a675bada59158d70` 字节相同。
* 本仓早期研究单元 `research/six-point-complete-monotonicity` 使用 `f0025b4e1f427ea012444cb6f6b25a3431650585`，该子树为 `c8dd7632b5f369c4b507857ba3d0cb0ac41cff49`，与旧单元最后提交 `29f7c543278db6c61f53fb9bf131c427549a294c` 对应。早期关于未完成部分的局部笔记不覆盖整合稿 `four-loop-face/face-uniform.md`。
* 数学入口为 `research-atlas-cache/problem/0038-six-point-complete-monotonicity/attempt/20261211-two-loop-identification/ATTEMPT.md`。独立评估针对 `d8bf8eafefe4d948075a183efe49fc9274cdefa9`。采用 `6d23fd365527cd4708c02bb88431f47cbe5d4241` 的公开输入和参考式号勘误，微分递推在 1609.00669v2 的式 (7)，并参照 `db984ab82a4965a720f9dd155721c08f36b02c17` 的五圈展示公式修订。已读至 `9475ffd5852c2deb9094d7d4b129f71b83c1e1a4`，后续高圈渐近不纳入这篇。
* 独立评估 `research-task/task/research-swarm/lean/review/high-loop.md` 的 SHA-256 为 `7468fae3d9b1be2defcd4d27fc346cdcc68708c9d2d26f8a9536ec051a770eaa`。评估建议优先读五圈面图 `012`，但实际日志最大诊断比值在 `021`，本文据日志更正。体图仍为 `0132`。此差异不改变证明条件。
* `research-atlas-comparator` 的状态记录 `41b69a05b610ec9399c26c761bac8edb16fb6721` 只给二圈原声明的验收。另稿二圈与本稿分开。四圈、五圈、区间实现和矩蕴涵均无 Lean 验收，未编译或重核验 Lean。

## 复核强度与后续

已完成作者表取出与反向核对、权八端点消元、取割列与四圈投影衔接、纯线和一阶法向表达式核对、有限低次与截面检验。已还原四圈径向词、双一阶生成函数、63 状态降维与 429 状态递推输入，及五圈两份有理表和两份二进制表。现有分割树、旧面区间记录与输入散列的检查结果见对应表。C++ 只作语法检查。

保留四圈旧面两法向族、无穷带、主张量与余项估计以及 Arb 包含关系，保留四圈在线分割覆盖与所有逐叶算术、五圈舍入半径及逐叶判号的条件。旧四圈体未存树。五圈存树与重放共享同一内核。未发起数值搜索、区间重放、Arb 重算或第三方审稿。若进入独立算术审查，按 [MAP.md](MAP.md) 分项处理。公开、外发及许可决策仍由 Owner 决定，未推送、发布或上传。
