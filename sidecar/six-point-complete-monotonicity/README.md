# 六点 MHV 振幅二圈系数的严格完全单调性

[Strict complete monotonicity of the two-loop coefficient of the six-point MHV amplitude](paper-en.tex)

本目录供本地审阅。论文用 BDS-like 归一化，耦合为 $a=g_{\mathrm{YM}}^2N_c/(8\pi^2)$。对 $P=\{u,v,w>0\mid u+v+w+2\sqrt{uvw}<1\}$ 上给定的二圈实系数 $E$，证明 $E>\pi^4/72$，且每个正总阶的独立混合偏导都有严格交错符号。物理余项的识别采用 GSVV 闭式。Henn 与 Raman 已报告低圈符号结论，一圈在本文中只作对照。全圈猜想仍开放。

**二圈原声明已通过 Comparator。** 运行使用 Lean 默认内核，未启用沙箱。一圈和两条二圈严格加强都有独立的编译与公理核验记录，未各自执行 Comparator。独立副本先有 37 份逐模块构建成功记录，二圈比较时构建其余 11 份。全部 48 份源码均与固定版本一致。

## 审阅入口

| 文稿 | 中文 | English |
| --- | --- | --- |
| 研究论文 | [PDF](output/pdf/paper-zh.pdf) · [TeX](paper-zh.tex) | [PDF](output/pdf/paper-en.pdf) · [TeX](paper-en.tex) |
| 成果重要性说明 | [PDF](output/pdf/significance-zh.pdf) · [TeX](significance-zh.tex) | [PDF](output/pdf/significance-en.pdf) · [TeX](significance-en.tex) |

* [优先权与前期推导](priority.md)区分已发表的低圈论证、较早的双五边形方案、实变量证明和形式化。该说明供本地追溯，不随匿名审阅包导出。
* [论文与 Lean 对照](source-map.md)覆盖 48 个证明与定义模块的 120 个定位，另有[中文原稿对照](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/proof.md)和[英文原稿对照](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/proof.en.md)。早期直接证明的式 (1) 至 (8) 依次对应论文式 (17)、(18)、(26)、(32)、(33)、(37)、(43)、(45)。
* [核验记录](verification.md)与[机器可读摘要](receipt.json)区分原声明与严格加强、增量编译与独立重建。证据固定在 `8e54204359186c424ff05c1df4b54a7cea80c374`，包括[二圈判定摘要](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/two.summary.json)与[原始压缩报告](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/two.report.json.gz)。可回查[原始公理输出](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/audit.log)和[模块摘要](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/module.tsv)。工具的使用方法见[双语复现说明](reproduction.md)。
* [双语正文](article/main.tex)由同一组公式、标签及[参考文献](article/reference.tex)生成。每段文字在 `\bi{英文}{中文}` 中分别撰写。[重要性说明](significance.tex)有自己的定义、推论与文献，可以单读。

## 阅读顺序

1. 若关心成果意义，先读两页说明。四个函数值之差把二元和三元导数的严格符号联系起来。
2. 若核对数学，先看定理 1.1 和式 (11)。式 (17) 保留加法常数。式 (26)、(27) 的两项通量与式 (33) 的端值识别是证明关键。式 (41)、(43)、(45) 分别处理一、二、三个求导坐标。
3. 若核对文献输入，见第 1 节的判别式、积分符号与耦合换算，以及附录的六边形变量变换。附录的文献等式没有作为 Lean 假设。
4. 若核对形式化，先看式 (46) 的定义和[二圈解答](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Solution.lean)。区别原题的非严格谓词与 `strict_mixed`、`coefficient_gt` 两个加强定理。

## 离线核对与恢复

在本目录运行以下命令，可直接核对固定提交和压缩日志，无需再启动 Lean。若从 Git 恢复本地审阅包，先按下节构建文稿，再运行末节两条整理命令。证明源码固定在 `64544727dc22dbb39bee0905a28f69e04e2a22bc`，配套材料的版本见[复现说明](reproduction.md)。

```sh
uv run --offline --no-project python -B script/stage.py
uv run --offline --no-project python -B ../../../../Lean/planar-n4-amplitude--lean/research/six-point-monotonicity-lean/work/verification/evidence.py
```

第二条命令的脚本随形式化单元迁到了 [planar-n4-amplitude--lean](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/evidence.py)，路径按两个仓库在同一工作区的位置给出。

保留独立构建目录时，还可用 `uv run --offline --no-project python -B script/receipt.py <独立构建目录>` 将原始单模块日志、实际编译产物清单及比较报告与归档交叉核对。要输出机器可读数据，取标准输出。目录应含 `project/` 和 `record/`。首次核对得到 37 个独立构建成功的日志，其余 11 个模块由二圈报告中的解答构建直接列出，未额外执行整套默认构建。

## 排版与检查

在本目录沿用本机 latexmk 设置，入口的首行指定 XeLaTeX，构建文件进入 `.aux/`。需要 Libertinus、Fandol 和 TikZ。优先使用本机的定理样式，缺少它时采用标准 amsthm。四份文档都内置参考文献。脚本依赖 Python 3.9 以上和 Poppler 命令行工具。

```sh
latexmk paper-en.tex
latexmk paper-zh.tex
latexmk significance-en.tex
latexmk significance-zh.tex
uv run --no-project python script/review.py --copy
```

[版面核查脚本](script/review.py)读取最终日志、PDF 文字与元数据、字体、页面文字边界、双语标签、引用和链接。加上 `--copy` 才从 `.aux/` 复制到 `output/pdf/`。本版另抽查了定理、截角图、形式化对照表、附录、文献及重要性说明的版面。两篇论文各 13 页，两份说明各 2 页。

## 本地交付包

[源码整理脚本](script/stage.py)直接读取固定 Git 对象，不依赖工作树头部恰好停在某个版本。缺省只核对。加 `--prepare` 可在本目录生成 `output/lean/`，内容包含纯源码、工具链与依赖清单、原声明、公理核验、授权声明、双语映射和回放入口，不复制既有编译物。它在已有目录中仅验证一致性，不覆盖差异。完整回放应在独立副本中按复现说明执行。

```sh
uv run --no-project python script/stage.py --prepare
uv run --no-project python script/bundle.py
```

[审阅包脚本](script/bundle.py)将四份 PDF、标准 amsthm 版 TeX、Lean 源码包与核验摘要整理成 `output/review.zip`。压缩包和生成的 Lean 目录均留在本机，不重复纳入版本库。包内使用相对路径，有独立 SHA-256 清单，不附 Git 历史、构建缓存、SyncTeX、本地研究笔记或私有配置。脚本不推送、不上传，不授予原始研究资料新的分发许可。
