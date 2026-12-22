# Reproduction guide · 复现说明

[Paper to Lean map · 论文对照](source-map.md) · [Build manifest · 构建清单](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/output/lake-manifest.json) · [Audit · 核验入口](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/Audit.lean)

The commands use the directory containing `input/`, `output/` and `work/` as the working directory. In a standalone distribution this is the package root. In the research repository it is the [formalization unit](https://github.com/TheorySwampland/planar-n4-amplitude--lean/tree/main/research/six-point-monotonicity-lean). The options below serve different purposes. A full replay already includes the build and the audit.

以下命令都从含有 `input/`、`output/` 和 `work/` 的目录运行。独立附件中它是包的根目录，原仓中它是[形式化单元](https://github.com/TheorySwampland/planar-n4-amplitude--lean/tree/main/research/six-point-monotonicity-lean)。完整回放已经包含构建与公理核验，复现时选用所需的路线即可。

## Fixed input · 固定输入

| Item · 项目 | Version or role · 版本或作用 |
| --- | --- |
| Lean | `leanprover/lean4:v4.37.0-rc1`, release commit `0b77e12952ad39077d80d8bd6b66d601f225c321` |
| Mathlib | `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`, the only direct Lake dependency · 唯一直接 Lake 依赖 |
| Proof · 证明 | `64544727dc22dbb39bee0905a28f69e04e2a22bc`, 48 files under `output/ResearchAtlas/` · 48 个 Lean 文件 |
| Companion material · 配套材料 | `510009cefead87abc0bee6a81ed0507f0af3ada1` adds the bilingual maps, expanded audit and replay. The Lean source tree is identical · 新增双语映射、扩展核验及回放工具，Lean 证明树不变 |
| Replay and audit · 回放与公理记录 | `7521fcb3cc2d1e1267e2473b31ea569133d281d2`, [original audit](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/audit.log) and stricter report checks · 原编译的公理记录及强化的报告核对，证明树仍相同 |
| Evidence · 证据 | `8e54204359186c424ff05c1df4b54a7cea80c374` includes the [summary](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/two.summary.json), [full report](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/two.report.json.gz) and [individual rebuild logs](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/build.log.json.gz) · 完整二圈报告及单模块重建记录 |
| Statement · 原声明 | `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`, three definition files and two challenge files · 三个原定义与两份原声明均逐字节保持 |
| Challenge SHA-256 · 一圈 | `1b5b5579efa063ba910b30edd3043dc5b029c07773fc044e63f39c706b3abfb7` |
| Challenge SHA-256 · 二圈 | `3641081f66e143c757f3bab18196a4b8516668eb2a9f4d152204bce04bf96997` |

The original [one-loop](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/OneLoop.lean) and [two-loop](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/TwoLoop.lean) files keep their statement placeholders for Comparator. The compiled solution library has no challenge import. The standalone package keeps the ten code, statement and build checksums from [input.sha256](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/input.sha256). Seven rows for background manuscripts are omitted with the manuscripts. The portable archive's `SHA256SUMS` additionally covers the entire distributed source set. Verify it from the package root with `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`.

[一圈](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/OneLoop.lean)与[二圈](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/TwoLoop.lean)输入各自保留原始的题面占位，以便执行 Comparator。证明库不导入这些题面模块。独立包保留十条程序、题面和构建文件的固定摘要，去掉未随包导出的七条背景文稿摘要。包根目录的 `SHA256SUMS` 还覆盖其余实际分发文件。可用上段的任一命令检查。

## Offline review · 离线核对

For a quick check from the package root, run the following commands. The [evidence checker](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/evidence.py) reads the saved files. It does not launch Lean, access the network or constitute another kernel run.

可先在包根目录运行以下命令。[核对脚本](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/evidence.py)仅检查源码、依赖与记录的一致性，不启动 Lean，不访问网络，也不替代实际内核核验。

```sh
uv run --offline --no-project python -B work/verification/evidence.py
gzip -dc work/verification/two.report.json.gz | shasum -a 256
```

The expected report digest is `28c68faf4f7539fa01344843c47cb1600c0eb637aa8190f4db2b0fe728258d07`. Only the original non-strict two-loop statement received a Comparator judgement. It was accepted with the default kernel on macOS, with `sandboxed=false`. The logs cover 37 separate module builds and the other 11 in the solution build. The one-loop result and two strict statements have their own compilation, type and axiom evidence. See [scalar.log](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/scalar.log) and [target.log](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/target.log). These records overlap with the 47-entry expanded audit.

上段列出原报告解压后的 SHA-256。只有二圈非严格原题获 Comparator 判定，使用 macOS 上的默认内核，未启用沙箱。独立重建由先期 37 个模块与比较时新构建的 11 个模块组成。一圈和二圈两条严格加强有单独的编译、类型与公理凭据，分别见[一圈记录](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/scalar.log)与[目标记录](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/target.log)。这些条目与 47 项扩展核验有重叠。

## Build and audit · 构建与公理核验

For a fresh machine use elan and Git. Keep the distributed toolchain and lockfile. In a fresh copy fetch the Mathlib cache once. Omit the cache step when the pinned dependencies are already available.

新机器使用 elan 和 Git，保留随附的工具链与锁文件。全新副本首次构建时拉取一次 Mathlib 缓存，已有匹配依赖时可省去缓存下载。

```sh
cd output
export LEAN_NUM_THREADS=1
lake exe cache get
lake build
lake env lean -j1 -DautoImplicit=false -DrelaxedAutoImplicit=false ../work/verification/Audit.lean
```

The [audit file](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/Audit.lean) checks both original types and the expanded two-loop quantifiers. Look for 47 `#print axioms` outputs, each with exactly `propext`, `Classical.choice` and `Quot.sound`. The two strict conclusions have separate checks. The two-loop challenge itself asks for smoothness and weak inequalities including zero. It does not ask for the stronger bound.

[核验入口](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/Audit.lean) 检查两个声明的原始类型与展开后的二圈量词。扩展核验的 47 个公理列表应各自恰含上述三项。严格下界和正阶严格符号均有单独核查。二圈原声明要求光滑性和含零阶的非严格不等式。

## Replay with Comparator · 含原声明比较的回放

Use an unprivileged Linux account with bubblewrap, elan, Git and uv. The script requires Python 3.9 or later. The [replay script](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/replay.py) accepts a new directory. The following is a complete run starting at the package root.

使用具备 bubblewrap、elan、Git 和 uv 的非特权 Linux 账户，脚本需要 Python 3.9 或更高版本。下面是一条完整命令，从包根目录运行，[回放脚本](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/replay.py) 要求使用新目录。

```sh
uv run --no-project python work/verification/replay.py replay
```

The script checks input digests and the local import graph, copies the sources without previous local build products, resolves the pinned dependencies, builds the modules serially and runs the expanded audit. Only then does it place the two original challenges in the copy under `replay/project/`. Local exploration directories, notebooks and physics data are unnecessary. The optional `--chains` groups linearly dependent targets to reduce repeated Lake invocations.

脚本先核对摘要与本地导入关系，在新目录复制源码，不复制既有的本题编译产物。按锁定依赖串行构建并执行扩展核验，随后才把两条原声明放入 `replay/project/` 相应的位置。无需研究草稿、笔记本或外部振幅数据。可选的 `--chains` 将依赖关系为一条链的目标合并，减少重复调用 Lake 的次数。

* Inspect `replay/record/version.log`, `build.log`, `audit.log`, `one.report.json` and `two.report.json`. Check each saved report against [one.json](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/one.json) or [two.json](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/work/verification/two.json). The solution and challenge must refer to their respective modules in the same namespace, with exactly one full theorem name, `definition_names = []` and the stated permitted axioms.
    * 核对各报告的模块名、原定理全名、空的定义占位列表和允许公理集合。空列表是因为函数定义已给定。
* Require `judgement = accepted`, successful builds and exports for both sides, successful `compare_statements`, `check_axioms` and `kernel_reports["Lean default"]`. Read `sandboxed` separately. A build or a matching type printed by Lean is insufficient evidence of a Comparator judgement.
    * 顶层判定、两侧的构建与导出、声明比较、公理检查及默认内核报告均应逐项检查。沙箱字段单独阅读。编译日志或类型输出本身不足以判定 Comparator 的结果。
* The replay uses the freshly built modules when comparing. For the stricter clean-start conditions in [the pinned Lake help](https://github.com/leanprover/lean4/blob/v4.37.0-rc1/src/lake/Lake/CLI/Help.lean#L432-L503), run Comparator separately for each loop on a pristine copy without a pre-existing `.lake/`. In each copy put the matching original input at `output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/<OneLoop|TwoLoop>/Challenge.lean`. From that copy's `output/`, use the command below with the matching configuration. Do not substitute an existing export.
    * 回放复用了在新目录中刚构建的本题模块。若需满足工具文档更严格的初始环境条件，应分别采用没有 `.lake/` 的全新副本，仅复制对应的原声明到上述位置。切换到各自的 `output/`，按圈数选择下方的一条命令。无需提供预先导出的文件。

```sh
lake comparator --config ../work/verification/one.json --json
lake comparator --config ../work/verification/two.json --json
```

## Scope and attribution · 核验边界与归属

The reported local verification and an independent rerun have different trust assumptions. A macOS run with `--no-sandbox` in the replay script corresponds to Lake's `--inadvisably-no-sandbox`. It should be restricted to trusted code. It does not have Linux process isolation. The choice of kernel checkers and the trust placed in the toolchain, original definitions, dependencies and any reused caches must be disclosed with a result. Checking two named theorems does not verify the physical derivation of their definitions.

本地核验与独立复现须分别说明信任前提。原脚本在 macOS 上的 `--no-sandbox` 对应 Lake 的 `--inadvisably-no-sandbox`，只适用于可信源码，未提供 Linux 的进程隔离。报告结果时还须说明所用内核，以及工具链、题面定义、依赖及复用缓存的信任边界。两条声明的核验不覆盖其物理定义的场论推导。

| Adaptation · 改编 | Provenance · 出处 |
| --- | --- |
| `TwoLoop/ScalarBase.lean` | [lean-DLMF](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/output/vendor/dlmf/ORIGIN), Landen identity for the integral-defined dilogarithm · 实积分二对数的 Landen 恒等式 |
| `TwoLoop/MomentFermi.lean` | [PaperLib](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/output/vendor/moment/ORIGIN), first Fermi–Dirac moment · Fermi–Dirac 一阶矩 |
| `TwoLoop/Commute.lean` | [PaperLib and Tau Ceti](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/output/vendor/commute/ORIGIN), local permutation of signed partial derivatives · 开集上的带符号偏导换序 |

Keep the file headers, all three ORIGIN files, their licenses and the [dependency inventory](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/output/vendor/dependency/manifest.json) with any distributed copy. The direct dependency is Mathlib. The pre-existing `Polylog.lean` and `Sign.lean` supply common calculus tools. Source searches of other projects confer no authorship or endorsement on their maintainers.

保留源码头、三个 ORIGIN 来源文件、对应的许可证与[依赖清单](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/output/vendor/dependency/manifest.json)。直接依赖为 Mathlib。已有的 `Polylog.lean` 与 `Sign.lean` 提供通用分析工具。查阅其他开源项目不表示那些项目参与了本定理的证明或为本结果背书。
