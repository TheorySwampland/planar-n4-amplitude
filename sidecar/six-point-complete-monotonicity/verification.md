# Verification record · 核验记录

The analytic and formal results refer to the real coefficient in equations (3) and (11) of the paper, on the region in (1). The declaration for loop order two uses the weak inequality in (46), including order zero. The strict statements in (4) are separate Lean theorems.

论文式 (1) 给出区域，式 (3) 与式 (11) 定义被证明的实函数。二圈原声明采用式 (46) 的非严格不等式，含零阶。式 (4) 的严格下界与正总阶严格符号另有独立声明。

## Source identity · 源码同一性

| Evidence · 证据 | Value · 核对值 |
| --- | --- |
| Lean proof commit · 证明提交 | `64544727dc22dbb39bee0905a28f69e04e2a22bc` |
| Git tree of the 48 Lean files · 48 个文件的 Git 树 | `8b8d2a9e292e9fad34623bdbd46e405dbd6fdf27` |
| Archived evidence · 证据提交 | `8e54204359186c424ff05c1df4b54a7cea80c374` |
| Original statement revision · 题面版本 | `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` |
| Two-loop challenge SHA-256 · 二圈原声明 | `3641081f66e143c757f3bab18196a4b8516668eb2a9f4d152204bce04bf96997` |
| Audit output SHA-256 · 公理原始输出 | `46e8b1ffae1707cb6908dbc76fd1c9ca5fb899ab927dc14ae38f605c4e934e29` |
| Module index revision · 模块核验表版本 | `ffb09cbb1354da0678b4251f4f37e50efa2ebf7e` |

The three definition files and two original statement files agree byte for byte with the statement revision. The two-loop solution imports 46 local modules including itself. It does not import the one-loop solution. Neither proof imports either challenge. All 48 local modules are covered by the union of the two import closures.

三份定义和两条原声明均与题面版本逐字节一致。二圈解答的导入闭包连自身共 46 个本地模块，不包含一圈解答。两条证明都不导入原题占位模块。两个导入闭包的并集覆盖全部 48 个本地模块。

## Original compilation · 原编译

Both fixed-order statements, `TwoLoop.coefficient_gt` and `TwoLoop.strict_mixed` compiled with Lean 4.37.0-rc1 and Mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. The focused audit prints the two principal types and the two stronger types. A separate audit of the scalar lemmas checks the one-loop statement without importing the two-loop solution. The expanded audit imports only the two solutions. The 47 reported dependency lists match the 47 requested declarations in order. Each list contains exactly `propext`, `Classical.choice` and `Quot.sound`. The audit also checks the expanded two-loop type.

两条固定圈数声明、严格下界及正总阶的严格符号均已编译。主定理核验列出两条原题与两条严格加强的类型。标量引理的核验不导入二圈解答，单独检查了一圈原声明。扩展核验只导入两份解答。47 项传递公理输出与核验入口中的声明顺序逐项相符，每项都恰含上述三项标准公理。核验入口还检查了展开后的二圈类型。

These three records overlap. Counts must not be added. 三次核验有重叠，项数不能相加。

| UTC on 2026-12-12 | Script and output in `work/verification` · 脚本与输出 | Scope · 范围 |
| --- | --- | --- |
| 03:05:16 | `ScalarAudit.lean` · `scalar.log` | 9 checks including one loop, independent of the two-loop solution · 一圈与八条一元结论 |
| 03:08:52 | `Target.lean` · `target.log` | Lines 1–10 give both original types, 11–20 the two strict results · 两个原题和两条严格加强 |
| 03:10:53 | `Audit.lean` · `audit.log` | 47 checks including intermediate lemmas and direct Mathlib dependencies · 扩展公理核验 |

## Separate reconstruction · 独立重建

The new project began without earlier build products for the local proof modules. It reused nine pinned Lake dependencies and their caches. All 48 proof files and the three build inputs matched the pinned version byte for byte. The module index independently matches all 48 source hashes and physical line counts. Of these, 43 have incremental build timestamps. The five original inputs are three definition files and two shared calculus modules.

独立项目从没有旧本题编译产物的目录开始，复用锁定的九个 Lake 依赖及其缓存。48 个 Lean 文件与三项构建输入逐字节匹配。模块核验表中的 48 个摘要和行数也与源码相符。43 个文件有增量编译时间，其余五个是三份原定义和两个已有的微积分模块。

At the module-index snapshot, 37 of 48 modules had individual successful rebuild logs, including the one-loop solution. An independent module log is distinct from the build phase of Comparator. See [the machine-readable record](receipt.json) for the precise inventory. The 47 axiom lists above come from the original compilation.

模块核验表记录时，48 个模块中有 37 个具有单独的成功重建日志，包含一圈解答。逐模块重建日志和 Comparator 内的构建步骤分开记录。详细清单见[机器可读记录](receipt.json)。上述 47 项公理记录取自原编译。

## Statement comparison · 原声明比较

**Comparator accepted the original two-loop statement.** The single target was `ResearchAtlas.Atlas0038SixPointCompleteMonotonicity.TwoLoop.two_loop_complete_monotonicity`. Dependency resolution, both builds, both exports, statement comparison and the axiom check succeeded. The sole kernel report, `Lean default`, also returned `success`. The configuration specifies no definition holes. The two-loop statement and the strictly stronger theorems share lemmas. Only the former was a Comparator target.

**二圈原声明的 Comparator 判定为 `accepted`。** 比较目标只有上面一条。依赖解析、两侧构建与导出、声明比较、公理核验及 Lean 默认内核检查均成功。配置没有定义占位。原题和严格加强共用若干引理。严格下界、正总阶严格符号与一圈结果各有自己的 Lean 声明及公理记录，均未另作 Comparator 比较。

The original 37 logs are preserved in `build.log.json.gz`. The solution build in the report explicitly lists the remaining eleven modules as newly built, through `TwoLoop.Solution`. Thus 37 individual rebuilds and 11 builds during comparison account for all 48 local proof modules. A separate project-wide `lake build` and another audit of the entire reconstructed project are not claimed. Source equality is bytewise. The direct compilation and Lake build do not promise byte-identical compiled objects.

最初的 37 份构建日志保存在 `build.log.json.gz` 中。原报告的解答构建输出明确列出新构建的其余 11 个模块，直至 `TwoLoop.Solution`。先前逐模块重建 37 个，比较时另构建 11 个，两阶段合计覆盖 48 个本地模块。此记录不宣称额外执行了完整项目的默认 `lake build` 和全套公理重放。逐字节一致性针对源码。直接编译与 Lake 构建产生的二进制文件可以不同。

| Two-loop report · 二圈报告 | Value · 核对值 |
| --- | --- |
| Comparator | `0.1.0`, `accepted`, exit code 0, 2026-12-12 04:08:08 UTC |
| Kernel · 内核 | `Lean default` only · 仅默认内核 |
| Sandbox · 沙箱 | `false`, trusted macOS run · 可信 macOS 本地运行，未启用沙箱 |
| Raw JSON · 原报告 | 37,259,612 bytes |
| SHA-256 before compression · 未压缩报告 | `28c68faf4f7539fa01344843c47cb1600c0eb637aa8190f4db2b0fe728258d07` |
| SHA-256 of gzip · 压缩文件 | `c01634dce6e82888db712de8c45c7a036d8e94dd226c24c0e8990a028ed0caa6` |

This was a trusted-source check with shared pinned dependencies. It did not provide process isolation or validation by a second kernel. The report contains Lake warnings recommending the module system for imports. They did not prevent acceptance. No independent external referee or peer review is implied by the machine judgement.

此次运行信任工具链、源码和锁定的共享依赖，未提供进程隔离或第二个内核的检查。报告中的 Lake 警告建议对导入使用模块系统，不影响此次判定。机器核验也不代表已经通过外部同行评议。

## Scope · 范围

The proof fixes all integration constants needed for this real function. Its interpretation as the physical coefficient relies on the published GSVV identity. The comparison with the double-pentagon formula in the appendix, a Wilson-loop derivation, analytic continuation and the all-loop conjecture lie outside the checked statements.

对这个实函数，证明内部确定了所需的积分常数。物理解释采用已发表的 GSVV 恒等式。论文附录的双五边形文献对照、Wilson 圈推导、解析延拓和全圈猜想均在核验范围之外。
