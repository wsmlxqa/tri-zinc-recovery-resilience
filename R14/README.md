# R14 | Capacity pooling across copper, lead and zinc recovery networks

Run from R14 after installing the pinned dependencies. See below for setup. The last stage figures14.py produces metric figures and overwrites earlier outputs. The original repository name refers to the earlier zinc study. 
- For a short run with the supplied inputs, run python core14.py, python summary14.py, python distance14.py, python batch40.py and python figures14.py, in this order. Only rebuildgeo.py requires the original 2022 and 2023 TRI ZIP files outside the directory to regenerate coordinate medians.
- Main policies: 1,000 paired seeds (0–999); see main2.csv and main3.csv. Seeds 0–99 are nested diagnostics for mechanisms, cross-year checks, LP and hazard weighting. Do not add these sample sizes. core14.csv stores fractions and pounds; c,l,z mean adverse Cu,Pb,Zn differences in lb. The timed and equal rules come from paired13.csv. summary14.py checks overlap and prints the paired round-by-preference contrast.
- Reference units: 1 lb = 0.45359237 kg. Display tables T2–T4 and S6–S9 use tonnes, S1 uses kt. Percentages are on a 0–100 scale. Intermediate files keep their original units. T1–T5 and S1–S9 in tables/ are distribution snapshots. Figure 6 is comparison_zh.pdf or comparison_en.pdf. Sensitivity plots are legacy exploratory files only.
- distance14.csv compares matched choice sets with and without distance (in 1,000 km); batch40.csv uses a request threshold of 40,000 lb. These are sensitivity checks, not observed outages.

# previous version | Multi-pollutant industrial recycling networks

本目录包含铜、铅、锌化合物回收网络的复现材料。进入 R14 后运行下列命令。安装依赖后无需联网。中文出图使用微软雅黑，英文使用 Arial。请在副本中运行，输出会覆盖同名文件。

```sh
python -m pip install -r requirements.txt
python reproduce.py
```

* Inputs: 2022–2025 annual EPA TRI M24 extracts, expanded.csv, weights.csv and fixed layout positions.csv. See [archive provenance](archives.csv) for national ZIP hashes and source.txt for RSEI. National archives are optional for re-extraction.
* Outputs: runs.csv and means.csv (baseline), stats.csv, overlap.csv and hubs.csv (networks), audit.csv, validation.csv, tests.csv and surface.csv (checks and extensions).
* Figures: [layers](layers.png), [ego](ego.png), [allocation](allocation_zh.png), [dynamics](dynamics.png), [surface](surface.png), [exposure](exposure_zh.png), [stress](stress_zh.png), [sensitivity](sensitivity_zh.png).  The runner calls fig10.py after plots.py to finalize selected panels.
* [Tables](tables/) T1–T5 and S1–S9 are static CSV exports including descriptive and algorithm tables. Re-running regenerates underlying numerical results, not these formatted exports.
* SHA256SUMS covers distributed files before execution. Plot metadata can change on re-rendering.

## Earlier additions
English figures use the _en suffix. The pooled Pb share is rounded. The sensitivity plot retains the legacy shared-list specification. See tests.csv for the variance-preserving comparison.
inference.py reuses the conditional-logit fit in tests.py. The sandwich covariance clusters choice scores by sender (G/(G-1) correction). The null assigns equal probability within eligible sets. Intervals use 1.96 standard errors. See inference.csv and the fit and highPb rows of tests.csv at k=4.
## Component notes

# TRI multi-pollutant recovery experiments

Run from this directory with Python 3.9+ and numpy, pandas and matplotlib. Tested versions are in requirements.txt.

1. The four annual CSVs suffice for the simulation. To rebuild them, download US EPA TRI Basic Plus national archives containing file 3A from https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-plus-data-files-calendar-years-1987-present and place 2022.zip through 2025.zip one directory above this folder. Run python extract.py. The EPA can revise annual records. The included derived CSVs fix the analysis vintage.
2. Run python model.py to create runs.csv and means.csv (19,200 runs). Summary on standard output includes observed network statistics. Random seeds 0 through 99 are paired within year and shock.
3. Run python robustness.py for three alternative score specifications (1,200 runs). Keep model.py unchanged when running this script, which generates variants from that source.
4. Run python plots.py for four bilingual multi-panel figures (PDF, SVG and 320 dpi PNG). Run python check_links.py for rolling checks of partner rankings. Run python tables.py for summary tables.

Annual columns s = reporting TRIFID, c = compound category, r = recipient identifier (syntactic RCRA filter), st = reported state, m = M24 reported lb. Sum state labels for each s,c,r. Identifiers alone do not verify physical facilities or permits. Cu, Pb and Zn are compound categories. No elemental records. Rank 1,2,3 = individual receiver by descending mass, 4 = joint removal. k = contacts, b = hypothetical standby fraction. Cu/Pb/Zn/total/worst are service fractions, loss is sum of category-level positive service losses relative to Dedicated, in lb. Reserve protects 50 percent. Cases represent counterfactual operations, not observed outages, emissions or exposure. See https://www.epa.gov/toxics-release-inventory-tri-program/common-tri-terms


R6 diagnostics: after model.py and robustness.py, run python audit6.py, python validate6.py, then python strong6.py. audit6.py prints category loss decomposition, thresholds and paired Monte Carlo errors and generates rounds.csv plus roundMeans.csv. Of 3200 horizon records, 1200 reproduce the main design. validate6.py checks those matches and monotonicity then creates validation.csv (next-year top-four coverage). strong6.py changes the relationship score from 3 to 6 for a further 400 runs. The diagnostic scripts use text substitutions on model.py: keep its formatting unchanged. Do not interpret simulated service as actual environmental emissions or realised recovery.

R7 network analysis. Run python network_stats.py to regenerate stats.csv (16 layer-year rows, density through CR3 plus largest in percent, HHI on 0-1 scale), overlap.csv (12 layer pairs, Jaccard and share overlap on 0-1 scale), and hubs.csv (receiving shares and rank within each layer). Then run python network_draw.py with Microsoft YaHei available. positions.csv locks 2024 node coordinates; if absent they are computed automatically. S/R prefixes separate source and receiver roles. The two outer rings arrange small connected components only for display, without geographic interpretation. Node area = 4 + 100*(receipt/126000000)^0.64. Line width = 0.29 + 0.95*(mass/126000000)^0.36. Ego diagram bands use 1 + 10*sqrt(mass/122000000) points. Grey sender columns are independently ordered by chemical combination in each panel. All edge masses in reported lb. 
## R9 replication
From this directory run python run9.py to reproduce new experiments from supplied CSVs. The baseline setup is described above. The fit is for the main routine destination on the 2022-to-2023 network only. The expanded run uses alternative 2024 data for the shock; ignore its ancillary 2025 diagnostics. To rebuild expanded.csv from the original EPA 2024 archive one directory above, run python expanded.py. The analysis itself does not need the archive.
tests.csv keys: case, seed, k (contacts), f (protected share). rate is aggregate service, loss is category displacement (lb), Cu/Pb/Zn are positive category losses, site is facility-category loss, empty is the count of exhausted accounts at the receiver level. lp4 is the four-contact pooled LP upper bound by seed independent of k and f. Only read lp4 for pooled four-contact comparisons. extra.csv contains the expanded sample grid.
base=reference scoring, fit=estimated weights, elig=common eligibility, avg=common eligibility and shared deterministic score, sync=also shared noise, equal=equal total standby per destination, flatSize=equal standby within category, lowPb/highPb=3/35 percent lead share holding total and copper fixed. Baseline grid trajectories share prefixes and must not be counted as independent runs. report9.py checks 900 reused results before plotting.
weights.csv in Cu, Pb, Zn order is taken from EPA RSEI v2.3.12 sheet Toxicity data columns ITW OTW (URL in source.txt). weighted.csv contains raw weighted workload and lead shares in percent, not emissions or RSEI risk scores.

## previous version paired experiments
Run python paired.py, python batch.py, python comparison.py in order, or use the full runner above. Seeds 0–999 use NumPy default_rng and common Gumbel draws. Seeds 0–99 overlap the mechanism subset. The validation assertion checks fourth-round pooled losses against that subset. Files paired13.csv and batch13.csv report rate in percent and losses in thousands of pounds. Select k=4 for the policy tables. D = dedicated, P = pooled, R = fixed protected percent, release = fully protected in round one only, equal = iterative equal shares across categories. km=0 disables distance decay. The batch minimum applies to outgoing requests in lb and allows partial acceptance. Optional geo.py rebuilds the coordinate medians from the national 2024 archive in the parent directory.
[Figure 6](comparison_en.png) · [Policy estimates](policy13.csv) · [Table S9](tables/S9.csv)
