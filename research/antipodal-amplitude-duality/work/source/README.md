# Source

This directory stores selected reference text and machine-readable research data downloaded on 2026-11-15 for the periodic differential-equation route. It does not change the authoritative problem input.

| Directory | Version-locked source | Retained data |
| --- | --- | --- |
| `arxiv-2605.28955v2` | [arXiv source](https://arxiv.org/src/2605.28955v2) | Two-loop NMHV ratio and hard-function symbols, ancillary format description, main and supplemental text, bibliography |
| `arxiv-2411.01571v3` | [arXiv source](https://arxiv.org/src/2411.01571v3) | Four-point MHV remainder coproduct table, 93-letter alphabet, paper text and bibliography |
| `arxiv-2012.12286v2` | [Version-locked ancillary file](https://arxiv.org/src/2012.12286v2/anc/cEandRsymbols.txt) | Pre-duality three-point BDS-like and remainder symbols; only loop orders one through three are used for the target |

[manifest.json](manifest.json) records the original source URL, byte size, and SHA-256 hash of every retained file. Original files are unchanged. Archives and unneeded figures/styles were not retained here.

The NMHV data encode symbols only. The four-point MHV remainder data include information beyond the symbol. The two sources use prefactor conventions that require explicit reconciliation; see [qbar-source.md](../qbar-source.md). A common-sign convention has been identified for the rational prefactors, but its pairing with the supplied multi-loop coefficient functions is not yet fully established.
