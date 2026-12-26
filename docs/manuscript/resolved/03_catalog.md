# An atlas of archived CICY presentations {#sec:catalog}

## Catalogue records, Hodge pairs, and product entries

The archive is the textual `CIProData/Cicy3` member of CIPro v1.0. The loader checks both the release ZIP and member digests and parses the data without evaluating Wolfram source code. It validates the ID sequence, matrix shape, inferred ambient dimensions, and the stored Euler relation. The archive carries one row per published presentation, with the matrix and IDs alongside `H11`, `H21`, `Euler`, `Favour`, and `IsProduct` [@cipro-release; @candelas-cicy]. Its display dimensions $n_i=\sum_aq_{ia}-1$ are inferred by the Calabi–Yau row equation in [@prop:adjunction]. This makes a row-sum equality calculated on those inferred dimensions an internal consistency check. A general user-supplied configuration needs its ambient dimensions as separate input.

::: {.definition #def:atlas_population title="Units counted by the atlas"}
A **presentation count** weights every released configuration ID once. A **non-product Hodge-pair count** weights every distinct stored pair $(h^{1,1},h^{2,1})$ once after omitting the rows flagged `IsProduct`. A pair's **multiplicity** is the number of non-product IDs with that pair.
:::

There are 7,890 released rows. The 22 product rows carry the stored placeholder $(0,0)$ and contribute $\chi=0$ to the presentation-level Euler distribution. The remaining 7,868 rows contribute 265 distinct Hodge pairs. The historical classification and Hodge computation give the lineage of the records. The Oxford distribution and CIPro release are separate data sources, and the present denominators bind to the latter [@candelas-cicy; @green-hodge; @oxford-cicy3-data; @cipro-release].

An individual Hodge pair fixes the Calabi–Yau threefold Euler number under the hypotheses of [@thm:hodge_euler]. Comparing diffeomorphism types of six-manifolds requires additional information, including integral cubic and Pontryagin data under the relevant classification hypotheses. A multidegree matrix also specifies a presentation, which matters when selecting an ambient basis. The census keeps distinct row IDs even when they share a Hodge pair [@wall-six-manifolds; @he-candelas-count].

## Euler frequencies and concentration across Hodge pairs

[@fig:cicy3_atlas] plots the distinct non-product Hodge pairs with their frequencies and displays the Euler counts for the whole archive. The archive has 70 distinct Euler values, from $-200$ to $0$. The median is $-40$, and the mode $-32$ appears in 613 records. Of the 52 zero records, 30 are non-products. The stored fields satisfy [@eq:hodge_euler] arithmetically on all 7,890 records, including the placeholder rows. The degree matrices independently give 7,890 exact scalar Euler matches by [@eq:archive_euler].

![Hodge coordinates and the discrete Euler distribution. (A) Each point is one of 265 recorded pairs among 7,868 non-product presentations. Color and marker area give the record multiplicity on a logarithmic scale. The bicubic and quintic identify the independently computed fixtures in [@tbl:geometry_fixtures]. (B) Each bar counts one exact stored Euler value across all 7,890 presentations. The dashed line marks the median. Products contribute only to the zero bar. The archive is treated as a finite census, so the counts have no sampling error bars.](../figures/cicy3-atlas.png){#fig:cicy3_atlas width=100%}

42 of the non-product pairs appear exactly once. The ten largest pair counts cover 2,419 presentations, and 21 pairs suffice to account for at least half the records when ordered by decreasing count. [@fig:cicy3_multiplicity] shows the concentration and the distribution of pair sizes. These sizes determine the weights in [@eq:atlas_measures].

![Concentration of recorded Hodge pairs in the non-product catalog. The cumulative curve ranks pairs by decreasing presentation multiplicity and shows the resulting share of 7,868 records against a dashed equal-weight reference. The distribution panel bins the 265 pairs by how many times they occur. Each pair contributes once to that histogram. The figure excludes the product placeholder and uses exact finite-catalog counts.](../../figures/cicy3-multiplicity.png){#fig:cicy3_multiplicity width=100%}

## Configuration shape and the archived favorability flag

Write matrix shape as $(m,r)$, with one row per ambient factor and one column per equation. [@fig:cicy3_structure] compares this two-dimensional shape distribution with the frequency of the archive's `Favour` flag by ambient factor count. The modal shape is $(7,8)$ with 647 records. The archive marks 4,874 rows favorable, accounting for 61.9% of the non-product records. The fractions in the figure use the entire non-product subset in each group, including the flagged and unflagged presentations.

Favorability concerns whether ambient divisor classes generate the divisor classes of $X$ in the given presentation. A geometry can admit multiple presentations, and the positive span of the inherited divisors is a separate Kähler-cone question. The comparisons use the released flag as stored for each row [@anderson-fibrations; @gray-wang-quotients].

![Configuration shape and released favorability flags. The shape panel counts all 7,890 presentations by number of ambient factors and number of defining equations. Color shows the cell count on a logarithmic scale. The flag panel groups 7,868 non-product presentations by ambient factor count and displays the fraction flagged favorable in each group. The group counts give the denominators. Light gray shape cells denote absence from this release.](../../figures/cicy3-structure.png){#fig:cicy3_structure width=100%}

## How the weights change the archive summaries

::: {.definition #def:atlas_measures title="Two measures on the same archive"}
Let $N$ count the non-product rows, $K$ count their distinct Hodge pairs, and $n_p$ be the multiplicity of pair $p$. A non-product row $i$ with pair $p(i)$ receives one of two probability weights.

$$
\pi_{\mathrm{pres}}(i)=\frac{1}{N},
\qquad
\pi_{\mathrm{pair}}(i)=\frac{1}{K\,n_{p(i)}}.
$$ {#eq:atlas_measures}
:::

The first measure selects a presentation uniformly. The second selects a pair uniformly and then chooses one of its presentations uniformly. This gives each pair total mass $1/K$ and retains every row's geometry and flags. Euler characteristic is a function of the Hodge pair, so its cumulative share under equal pair weights is the fraction of pairs at or below the threshold. The pooled favorability share under those weights instead averages the flag fraction within each pair. For either measure, let $G_\pi(x)$ be the cumulative Euler share and let $q_\pi$ be the lower median.

$$
G_\pi(x)=\sum_{i:\,\chi_i\leq x}\pi(i),
\qquad q_\pi=\min\{x\in\{\chi_i\}: G_\pi(x)\geq {\tfrac{1}{2}}\}.
$$ {#eq:atlas_euler_cdf}

The non-product median shifts from $-40$ to $-62$ when pairs get equal weight. At $\chi=-58$, the cumulative shares are 19.27% for presentations and 55.09% for pairs. The largest absolute gap is 35.83 percentage points, computed before rounding either share. Panel A in [@fig:atlas_comparison] shows the full discrete distributions.

The flag also changes across records of the same pair. The archive contains 130 uniformly flagged pairs, 57 uniformly unflagged pairs, and 78 pairs with both flag values. The mixed pairs account for 29.43% of distinct non-product pairs. The most common pair, $(9,21)$, has 168 flagged presentations among 354 and spans 5–9 ambient factors.

::: {.proposition #prop:atlas_standardization title="Decomposing the pooled flag difference"}
For $s=\mathrm{pres},\mathrm{pair}$, let $w_m^{s}$ be the probability mass at $m$ ambient factors and let $f_m^{s}$ be the flagged share conditional on $m$. Set $\bar f_m=(f_m^{\mathrm{pres}}+f_m^{\mathrm{pair}})/2$ and $\bar w_m=(w_m^{\mathrm{pres}}+w_m^{\mathrm{pair}})/2$. Then

$$
\begin{aligned}
 \sum_m w_m^{\mathrm{pair}}f_m^{\mathrm{pair}}
 -\sum_m w_m^{\mathrm{pres}}f_m^{\mathrm{pres}}
 &=\sum_m (w_m^{\mathrm{pair}}-w_m^{\mathrm{pres}})\bar f_m \\
 &\quad+\sum_m \bar w_m(f_m^{\mathrm{pair}}-f_m^{\mathrm{pres}}).
\end{aligned}
$$ {#eq:atlas_standardization}

Expansion within each $m$ cancels the two cross products. The identity assigns the difference to ambient-factor composition and within-group rates symmetrically [@kitagawa-rates].
:::

Under equal pair weights the pooled flagged share rises from 61.95% to 64.74%, a change of +2.79 percentage points. The conditional share falls at ambient factor counts 4, 5, 6, 7, 8, 9, 10, 11. The change in weights gives +11.50 points, and the change in within-group rates gives -8.71 points through [@eq:atlas_standardization]. The different composition accounts for the direction of the pooled change. These are exact comparisons of two measures on the same finite archive. The last ambient-factor group has 3 rows, which helps explain the limits of comparisons at the edge of the record distribution.

![Sensitivity of the non-product archive to the unit of counting. (A) Cumulative Euler shares under the two measures. The bracket marks the largest absolute difference on the archived Euler support. (B) Share of total weight at each ambient factor count. (C) Flagged share conditional on ambient factor count under either measure. (D) Ambient composition, within-group, and net changes in the pooled flagged share in percentage points. The complete group denominators and rational weights are preserved in the analysis data.](../../figures/atlas-comparison.png){#fig:atlas_comparison width=100%}

In the dashboard, a selected record exposes its degree matrix, dimensions, and flags, linking aggregate atlas marks to inputs for another calculation. The weighted summaries above use the non-product rows of the released threefold census. The upstream distribution also includes fourfolds, alternative presentations, symmetry actions, and model-building data [@anderson-cipro; @gray-cicy4-classification; @gray-cicy4-proceedings; @gray-cicy4-invariants; @candelas-small-hodge].
