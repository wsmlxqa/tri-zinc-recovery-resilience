# [R15 | Threshold experiment and independent simulation draws](R15/)

Uses the [R14 base model](R14/). [Results](R15/threshold15.csv) and [exceedance curves](R15/threshold.pdf).

# [R14 | Multi-pollutant recovery networks and capacity pooling](R14/)

[Six policies and two preference models](R14/main3.csv) | [Distance estimates](R14/distance14.csv) | [Figures and reproduction](R14/README.md)

# [R13 | Copper, lead and zinc compound recovery networks](R13/)

The repository name reflects the original zinc-only study. R13 covers three compound groups. See [replication instructions](R13/README.md) and [paired results](R13/policy13.csv).

# [R12 | Updated replication package and English figures](R12/)

# [R11 多污染物回收网络 | Replication package](R11/README.md)

[Data, scripts and figures](R11/) · [12 tables](R11/tables/)

Earlier zinc-only study below.

# TRI zinc recovery | replication files

Python 3.9.7. Run from the repository root in a clean copy. Install with python -m pip install -r requirements.txt, then run python reproduce.py. This overwrites generated outputs. For a quick numerical check run python checks.py. No external requests are needed when the four annual CSVs are present.

## Inputs

US EPA TRI Basic Plus, file 3A. https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-plus-data-files-calendar-years-1987-present

Annual files data/2022.csv through data/2025.csv contain N982 / M24 domestic transfers. s and r are sender TRIFID and receiver FRS identifiers. lat/lon and x/y are sender and receiver coordinates in degrees. m is reported chemical mass in pounds. Preserve identifiers as strings. These are transfer records, not verified spare capacity or emergency commitments.

Original national ZIP files are available from the URLs in data/sources.csv and data/source25.csv. Check SHA-256 against these manifests before re-extraction. EPA archives may change. For optional raw extraction place 2022.zip through 2025.zip in the parent folder, run python extract.py and python holdout.py --extract, then reproduce.py. Missing archives trigger curl downloads during extraction.

## Outputs

- simulate.py and sweep.py: runs and reserve sensitivity. checks.py tests conservation implications and closed-form cases.
- access.py, frontier.py and crowding.py: eligibility, allocation bounds, distance frontier and shortlist tests.
- adaptive.py, holdout.py and pairs.py: feedback trajectories, later-year replication and paired resampling.
- switch.py and validation_extra.py: destination tests. tables.py and extra_tables.py export five CSV tables. Coverage and related shares in tables 4 and 5 use fractions.
- atlas.py and redraw.py: six figures in PDF and PNG. Run redraw last. figures.py is a legacy plotting script. The labels in panel A of loss use rounded baseline values and must be updated for different data.

Scenario parameters and random orders are simulated. No outage events are coded from missing links.
