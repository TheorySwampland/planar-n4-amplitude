# Reproduction guide · 重现指南

This is a self-contained review layout with a single public amplitude input for reconstruction. The [claim map](MAP.md) distinguishes mathematical implications, repeated checks and remaining hypotheses. Every path below is relative to the extracted review directory unless a command changes directory. The reference hashes describe the supplied bytes. Compilers, timing fields and metadata can change the bytes of a fresh build.

本指南从解压后的匿名目录出发。第 1 节只做离线结构和有理数检查。第 2、3 节从公开作者表重建固定代数输入。第 4、5 节仅供另行审阅时复算完整区间证书，默认检查不会启动这些计算。第 6 节是排版入口。全程无需其他研究仓或 Lean。各项核验的逻辑范围见[对应表](MAP.md)。

## 1. Offline inspection · 离线检查

Use CPython 3.9 or later with assertions enabled. The offline scripts were tested on 3.9.6 and 3.14.6. Do not set `PYTHONOPTIMIZE` or pass `-O`. For reconstruction with the package versions below use Python 3.14.6. The first four scripts require only the standard library. The PDF check additionally uses Poppler commands `pdftotext`, `pdffonts` and `pdfinfo`. No program below this heading evaluates a density on a box, calls Arb, downloads input or compiles TeX.

```sh
python3 -B script/bundle.py
python3 -B certificate/check.py
python3 -B certificate/chart.py
python3 -B certificate/low.py
python3 -B script/review.py
```

* [bundle.py](script/bundle.py) verifies all listed SHA-256 digests in [the manifest](SHA256SUMS). The manifest does not hash itself. No repository metadata is needed.
* [check.py](certificate/check.py) uses its own tree traversal. It checks 6 and 24 permutations, every axis, both children, the mask of axes still touching zero, node counts and depths. The four-loop check reads aggregate counts only. It checks the recorded scalar signs, the adjacent harmonic sums at the finite cutoffs, 41,391 distinct printed intervals, the five-loop harmonic computation from `line.json` and the final section polynomials.
* [chart.py](certificate/chart.py) checks the positive polynomial units, the direction of all monomial powers in $W$, integer bounds on four-loop residue combinations and the logarithm projections from `system.txt`. [low.py](certificate/low.py) checks the 3,527-word symmetry and 24 projected low coefficients directly from the coloured words.
* [review.py](script/review.py) checks PDF digests, text extraction, embedded fonts, page bounds, language selection, references and inline mathematics against the shared source. The build log checks are available after a new build.
* Final counts, pointwise interval validity and formal verification are different questions. The scripts do not transform recorded positivity into a proof of valid floating-point rounding.

若已有 `uv`，可将每条 `python3 -B` 换成 `uv run --no-project python -B`。树遍历只证明分割结构，读取 Arb 区间只证明所存区间的下端。完整复算应在副本进行，以保留原有证据。

## 2. Exact input · 公开数据与精确重建

The raw file is by Caron-Huot, Dixon, McLeod and von Hippel, [arXiv 1609.00669v2](https://arxiv.org/abs/1609.00669v2), [Steinmann data](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html). Obtain the unmodified bytes. SHA-256 is `337fa11cb69400d82eafcd3318086198e6da4b151fdfcf7eb90e6aa6e1454b72`. The reader parses a restricted exact arithmetic syntax and never evaluates Mathematica code. No raw table or complete matrix export is distributed. The fixed public input is sufficient for every calculation, including the earlier four-loop face code.

In one shell, start from the directory containing this guide. Use fresh directories. The download line may be replaced by copying the same unmodified file into the indicated location.

```sh
set -eu
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 UV_PYTHON=3.14.6
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
review_root="$PWD"
mkdir -p tmp
scratch="$(mktemp -d "$review_root/tmp/rebuild.XXXXXXXX")"
cp -R certificate "$scratch/certificate"
cd "$scratch/certificate"
curl -fsSL 'https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m' \
    -o work/hexagon_coproducts_5loops.m
uv run --no-project python -B physical.py --extract
uv run --no-project python -B physical.py
uv run --no-project python -B project.py
uv run --no-project python -B simplex.py
uv run --no-project python -B fifth/seed.py
uv run --no-project python -B bridge.py
uv run --no-project --with gmpy2==2.3.2 python -B edge.py
uv run --no-project python -B fifth/harmonic.py > "$scratch/harmonic.json"
cmp "$scratch/harmonic.json" fifth/harmonic.json
```

[physical.py](certificate/physical.py) builds the exact tables by ascending weight, combining equal sparse slots before projection. The two signed rows are `euvw[4]/16` and `-euvw[5]/32`. The exported amplitude rows omit the sign, which the consumers apply. [project.py](certificate/project.py) contracts the top block to the single four-loop row for the older derivative programs. It omits numeric corner strings. The complete value at the corner is read separately from exact data. [bridge.py](certificate/bridge.py) checks the projection of the common three-cut column onto the four-loop data. [edge.py](certificate/edge.py) compares the radial solution to both stored edge and first normal expressions, including period monomials.

先执行 `simplex.py`，再重建旧表。该程序固定了原始证据文件的字节散列。新导出的精确矩阵与旧 Wolfram 导出有相同的数学字段，但不含未参与证明的数值字符串。用新表重建的某些输出会记录不同的来源散列。完整函数值使用精确角点多项式，正次递推可省去不作父节点的最高权常数。

### Five-loop reductions · 五圈降维

Continue from the scratch certificate directory. These commands construct finite matrices and perform exact algebra and integer residual comparisons. They do not traverse the interval partitions.

```sh
uv run --no-project --with gmpy2==2.3.2 python -B fifth/reduce.py
uv run --no-project --with gmpy2==2.3.2 --with numpy==2.5.5 python -B fifth/balance.py
```

| File under `certificate` | Expected SHA-256 |
| --- | --- |
| `work/four-loop-scan/system-exact.json` | `29665b63776adb07cd20d7250151227ca91d9698e21e42f1a0c3a6d92274ceb6` |
| `work/five-loop-scan/system-exact.json` | `a13c8015ec7ab65995295f49ade3006fb06828974b2d4dffecbad26740c1f0e3` |
| `work/four-loop-scan/system.json` | `b30385bc258d74c8a6905b18e88e39df53641208d0caf3668a006e55d083b91d` |
| `fifth/cols.json` | `cc37a6585a71a73076b55bdc7089badba1d02a954d0bf6a451ba6fe1fa2260e3` |
| `fifth/face.json` | `16840b3eb5a7dbd8cdffdcf57082594455493fd1356b04dcbacb463c15fee5b9` |
| `fifth/bulk.json` | `ac7f58c45ee9941f41da705257c20734081ad3629b8dee747363b4e8dab0df83` |
| `fifth/face.dat` | `d2865d620d42594b2e9b4103d9737dd1295a8619b0bbdaa97923c1cdae7b39a1` |
| `fifth/bulk.dat` | `2feef74f76328e9a4732fed6f8c784f828cd290ab2586cd7e4bafe2aaf69ea54` |
| `fifth/face.tree` | `9b4706f7635961d7a38846dacf87659b946045a5eaa1b20a9d9714f9a1ced0ed` |
| `fifth/bulk.tree` | `19450f6be6315fad509101c740cb3e4f9bc698bb711e769c446bb49ec062bedd` |
| `bulk/system.txt` | `dd3e599d596b40b880b2509044658846d1c24036d6e55da40d8f77a528ba401b` |
| `bulk/log.txt` | `b6f8962acd86420563f1d10499d2c8d80a76a7a78b78ff5eb7fbcb6f82fad10d` |
| `work/four-loop-face/certificate-engine/data.txt` | `e22d943ddf6c7ce0771a21290ce0d858a34e3f5153b26140ba19ad76e5c3be27` |
| `work/four-loop-face/certificate-engine/certificate-coefficient.jsonl` | `1bec1bedfebf7e05569be0aa2cb2898db53af0244b6315af4e89d7ee8ba9fcd8` |

The exact-only systems, the projected matrix and the last four generated five-loop matrix files are rebuilt on demand. The four-loop face and bulk programs use different projections. For the face, the input matrix preparation needs both `system.json` and `system-exact.json`. The fifth-order verifier also includes `bulk/ball.hpp` and `bulk/transport.hpp`, so the sibling layout must be retained.

精确版矩阵和五圈降维、变基中间表按需生成。五圈程序与四圈共用两个头文件，不能只拷贝 `fifth` 子目录。五圈的符号论证不依赖四圈结论。

## 3. Boundary and bulk algebra · 四圈边界与体内代数

The commands in §§3–5 are a checklist for a full independent examination. See [MAP.md](MAP.md) for the subset actually repeated in preparing this edition. The commands continue in the scratch directory from §2. Do not run generators over the reference copy. Their outputs may replace earlier files in the scratch copy. Exact integer data, report times and source-digest fields have different comparison rules.

```sh
cd "$scratch/certificate"
uv run --no-project python -B bulk/cut.py
uv run --no-project python -B bulk/basis.py
uv run --no-project python -B bulk/logrows.py

line=work/four-loop-line
face=work/four-loop-face
engine="$face/certificate-engine"
for name in derive tail certificate
do
    uv run --no-project --with sympy==1.14.0 python -B "$line/$name.py"
done

for name in derive initial first-normal first-normal-coefficient first-normal-certificate \
    normal-family normal-family-tail normal-family-certificate normal-family-principal \
    principal-uniform-new
do
    uv run --no-project --with sympy==1.14.0 python -B "$face/$name.py"
done
uv run --no-project --with sympy==1.14.0 python -B "$face/principal-residual.py" --minimum-index 3 8 64
uv run --no-project --with sympy==1.14.0 python -B "$face/principal-residual-bulk.py" \
    --minimum-index 64 --threshold 81/16
uv run --no-project --with sympy==1.14.0 python -B "$face/principal-band.py"
uv run --no-project --with sympy==1.14.0 --with gmpy2==2.3.2 python -B work/four-loop-bulk-line/derive.py
uv run --no-project --with sympy==1.14.0 python -B "$engine/prepare.py"
uv run --no-project python -B "$face/certificate-engine-principal-core.py"
uv run --no-project python -B "$engine/check-domain.py"
uv run --no-project python -B "$engine/verify-certificate.py"
uv run --no-project python -B "$review_root/certificate/compare.py" "$scratch/certificate"
```

* The first three commands concern the 63-state cut system. The reduction checks 18,762 words, reconstruction in the reduced bases and flatness. The other programs address the separate four-loop edge, mixed face and eight low coefficients from the two transverse increments. The projected bulk line is built with an explicit Python invocation. Its original inline dependency declaration predates the version used here.
* For the face, the relevant tests include the first normal shift at 3 and second normal shift at $39/5$, the 422-term tensor including 257 terms with leading zeros, the 24 bivariate coefficients and 14 one-index orientations, the 49 small tensor entries and the signed residual. Check the residual at each of $N=3,8,64$. Only then apply the $81/16$ threshold and the directional band polynomials. The cutoff pair $i=j=90$ belongs to the region covered by the simultaneous harmonic threshold.
* The function `common.interval` and the module `principal_mzv.py` carry out the zeta comparisons. The condition on each negative multiplier is certified by rational intervals even when an ordering was initially guessed using approximate values. Inspect inequality direction in (A.6)–(A.8). The final band is evaluated with upper index 95 and intersected with $j\le89$ for the residual finite set.
* The checks just above regenerate a domain and aggregate the stored balls. Compare the domain, the sparse input and all scalar decisions independently. The domain requires 41,391 targets and 52,701 cells. The [comparison program](certificate/compare.py) checks the two generated systems, the projected system and all four generated five-loop tables by digest. It compares the displayed boundary data after excluding only serialization hashes and timing fields, and compares the prepared domain and engine input by bytes. It cannot establish that a pre-existing file was regenerated.
* The low-coefficient program `simplex.py` is deliberately anchored to the original retained HPL data. Run it **before** overwriting the scratch expressions. After regeneration, use `compare.py` against the untouched reference. In particular the 193 terms of `four-loop-bulk-line/hpl.json` are compared as mathematical records, including the word, power and exact coefficient. Time measurements and source serialization fields are not mathematical claims.

四圈体的 63 维系统与四圈面的 429 状态递推有不同输入。旧面的两族法向估计、无穷带和 41,391 对有限补集分别对应附录 A。第 3 节最后的聚合只读取存档区间。若重新生成旧表，须按新输入散列重建清单，再作数学字段对照。不能把格式或计时变化误作系数变化，亦不能把仅有相同文件的比较当作重新计算。

## 4. Independent Arb check · 独立复算四圈有限补集

This optional calculation is separate from reading the stored intervals. The recorded environment had FLINT 3.6.0 with Arb, GMP and MPFR, on an LP64 platform. Supply the installation's include and library paths through the compiler environment if needed. Use a new output prefix. No optional truncation arguments are used.

```sh
cd "$scratch/certificate"
face=work/four-loop-face
engine="$face/certificate-engine"
clang++ -std=c++17 -O3 "$engine/engine.cpp" -lflint -lgmp -lmpfr -o "$scratch/arb-face"
"$scratch/arb-face" "$engine/data.txt" "$face/core-domain.txt" 128 "$scratch/arb-result" 200
uv run --no-project python -B "$engine/verify-certificate.py" \
    --certificate "$scratch/arb-result.json" \
    --coefficient "$scratch/arb-result-coefficient.jsonl" \
    --output "$scratch/arb-verification.json"
```

The required result is every prescribed pair exactly once with a positive rigorous lower endpoint. The check at $(3,3)$ must overlap the radial expression. A fresh calculation should use the generated data and verify every entry of the domain. The archived ball computation is an explicit hypothesis until the arithmetic has been checked.

本步应逐个验证所有目标的严格正下端，并核查 $(3,3)$ 的径向表达式与球重合。它不会由读取原始区间或相同的程序散列自动完成。

## 5. Continuous intervals · 连续区间证书

These optional checks need an IEEE binary64 environment, round-to-nearest, gradual underflow, exact dyadic centres and no contraction or reassociation. Leave assertions enabled. The recorded environment was arm64, Apple clang 21.0.0, build `clang-2100.4.1.1`. The arithmetic assumptions in Appendix B must also be justified on the actual compiler and machine. A second implementation should scrutinize the integer conversions, the last diagonal logarithm, every change in tangential scale, zero-axis supports, the exceptional face rows, accounting of the final degree group and every one-sided lower test.

### Five-loop fixed partitions · 五圈固定分割

The following commands are for a reader undertaking a full arithmetic replay. The data come from §2. The supplied trees prescribe every split. Each chart begins with its permutation and node count. The preorder encoding uses `0` for a leaf and `1` through the dimension for an axis, with the lower child first.

```sh
cd "$scratch/certificate/fifth"
clang++ -std=c++17 -ffp-model=strict -Wall -O3 -ffp-contract=off -fno-fast-math \
    verify.cpp -o "$scratch/verify-five"
"$scratch/verify-five" face > "$scratch/face-run.txt"
"$scratch/verify-five" bulk > "$scratch/bulk-run.txt"
```

Require successful termination of every test, all chart and zero-mask counts, and no unread nodes. The saved reference logs are [face.txt](certificate/fifth/face.txt) and [bulk.txt](certificate/fifth/bulk.txt). The counts by chart must agree on a fixed partition. Last digits of printed diagnostics are not the decision criterion. The originally reported replay reused the numerical code from the partition construction. An independent arithmetic audit is still needed.

### Four-loop online subdivision · 四圈在线二分

No four-loop partition tree survives. The following verifier must construct a cover as it computes. Reading the [24 chart summaries](certificate/bulk/verification.txt) alone is insufficient. These commands are given for a future independent verification and were not run to prepare this review copy.

```sh
cd "$scratch/certificate/bulk"
clang++ -std=c++17 -ffp-model=strict -Wall -O3 -ffp-contract=off -fno-fast-math \
    verify.cpp -o "$scratch/verify-four"
"$scratch/verify-four" > "$scratch/four-run.txt"
```

Require strict interval tests on all leaves of every chart and successful exit. A different subdivision can change node counts. The optional `return.cpp` checks consistency of paths, which by itself cannot prove a lower bound. A future independent run should retain the full tree together with its checked lower endpoints.

五圈的固定树重放与四圈的在线二分有本质差别。前者能先核覆盖、再独立核算术。后者只存汇总，完整检查必须重新得到有效覆盖。该审阅件没有启动上述两种计算。对照日志时，最终判据是每个所需不等式的下端严格为正及所有图成功结束。

## 6. Typesetting · 单语排版

The four top-level entry files are independent. Compile one at a time from the review root. They use XeLaTeX, supplied references, standard TeX Live packages, Libertinus, Latin Modern and Fandol. If the optional `yurie-thm` package is absent the source supplies an `amsthm` fallback. No external bibliography tool or shell escape is required.

```sh
cd "$review_root"
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error paper-en.tex
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error paper-zh.tex
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error significance-en.tex
latexmk -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error significance-zh.tex
python3 -B script/review.py --build .aux
```

Both the local theorem style and the fallback were tested. In a separate extraction, all four files built against the standard distribution alone, with matching page counts, labels and citations. The regular local configuration also accepts `latexmk <entry>.tex` by reading the XeLaTeX magic comment. Each Chinese main file defines `\ChineseEdition` before loading [format.tex](format.tex). The macro `\bi{English}{中文}` selects only one branch at typesetting time. `\BriefEdition` selects the significance-note format. The four final PDFs are monolingual, with shared equations and bibliographic records. The [receipt](receipt.json) applies to the delivered bytes and the checked builds. Date fields and font subsets may vary after recompilation.

四个入口各自产生一个单语文档。已在不加载本地定理宏包的独立解压目录编译全部四份，页数、标签与引文均相符。公式与参考文献共源，中文入口预定义 `\ChineseEdition`，说明入口另定义 `\BriefEdition`。默认检查不会改写原件。重新编译后用 `--build .aux` 检查当前日志、缺字、溢出、引文、标签和文本。重编日期与字体子集可能影响文件散列。

## 7. Portability changes · 便携化改动

The [original digests](certificate/source.json) identify the 91 imported items before adaptation. Of these, 78 files are unchanged byte for byte. The other 13 have the following limited changes.

* `residue.py` and `physical.py` keep the restricted table reader and exact-field extraction. Unrelated higher-order analysis, archive fallback paths and the comparison to a separate local export were removed.
* The comments in `bulk/cut.py` and `fifth/seed.py` now describe the mathematical operations directly. The radial formulas in `work/four-loop-bulk-line/kernels.json` refer to (2.3). The original symbolic derivation digest is retained.
* Only the four counting helpers from `certificate-engine-core.py` and the scalar interval routines from `hpl-certificate/common.py` are needed. The two domain-writing scripts use basenames. The count document records basenames, and `manifest.json`, `check-domain.json` and `verification.json` bind the portable inputs and aggregation.
* The seven added Python programs at certificate level are `bridge.py`, `chart.py`, `check.py`, `compare.py`, `edge.py`, `low.py` and `project.py`. No sign kernel, partition, recorded interval or acceptance threshold was changed.

原始散列表含 91 项，其中 78 项逐字节不变。其余调整限于公开输入路径、程序裁剪、注释、来源定位及依赖散列重建。七个新增程序用于核对或格式衔接。未改算术内核、分割、原始区间或验收门槛。
