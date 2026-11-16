# Published hexagon-space extension

Research date: 2026-11-15. The exact 80-column failure in [product-fit.md](product-fit.md) concerned the supplied five-loop subset. The published larger basis described here has now been imported and tested: [the full-function fit](full-basis-fit.md) and [maximal-symbol fit](full-basis-symbol-fit.md) both exclude the weighted first moments from the complete physical first-entry class. This inventory records the source and size of that tested space.

## Primary source

[Dixon, von Hippel and McLeod, arXiv:1509.08127v1](https://arxiv.org/abs/1509.08127v1), appendix A, constructs a complete irreducible first-entry hexagon basis through weight eight. Its weight-six odd representatives are $A_1,\ldots,A_{11}$ with their specified permutations. The orbit counts give 33 functions. The earlier [Dixon, Drummond, von Hippel and Pennington, arXiv:1308.2276v2](https://arxiv.org/abs/1308.2276v2), appendix A, supplies the lower-weight coproduct definitions.

| Odd primitive weight | Supplied subset | Published full basis |
| --- | ---: | ---: |
| Four | 2 | 3 |
| Five | 6 | 10 |
| Six | 13 | 33 |

The full counts are irreducible counts modulo lower products. They do not count only cyclic representatives. The weight-six orbit decomposition is two six-cycles, six three-cycles, and three singlets: $12+18+3=33$.

Version-locked source archives and extracted TeX are retained under [1509.08127v1](source/1509.08127v1/provenance.json) and [1308.2276v2](source/1308.2276v2/provenance.json). The author webpage supplies the byte-exact odd weight-six and seven coproduct files, even weight-six file, and integrability relations; their URLs, redirect destinations, sizes, and hashes are in [ancillary-provenance.json](source/1509.08127v1/ancillary-provenance.json). The original files are reference data and must not be reformatted.

## Candidate size

Using the full three weight-four odd primitives, ten weight-five odd primitives, and the same complete even lower spaces of dimensions ten and twenty-nine, the product partition becomes

\[
3\cdot10+10\cdot3+29\cdot1=89
\]

candidate lower products. Adding the 33 weight-six primitives gives 122 slots, larger by 42 than the supplied generated algebra. The completed adapter proves all 122 independent, maps the old 80 directions into them, and passes all 858 weight-six integrability equations after the separately recorded [period correction](full-basis-period.md). Its maximal-symbol space has dimension 115. The linked fit notes give the subsequent exclusion certificates and their precise scope.

The lower definitions use $\widetilde\Phi_6$, $F_1$, $\Omega^{(2)}$, the odd weight-five functions $G,H_1,J_1,K_1$, and even functions including $M_1,N,O,Q_{\rm ep}$, together with ordinary HPLs. The source fixes integration constants at $(1,1,1)$, with the physical $\Omega^{(2)}$ convention retained. Mapping to the existing $G[n,k]$ system must use both coproducts and constants; matching names or symbols alone is insufficient.

The separately proved [algebraic purity](purity.md) of the weighted moments does not imply a nine-letter alphabet or the physical first-entry condition. Even a complete exclusion of this enlarged hexagon class would therefore require a further argument before excluding a more general positive-kernel representation of the amplitude.
