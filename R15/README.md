# R15 | Threshold sensitivity supplement

Use alongside the [R14 inputs and model](../R14/). Install dependencies with python -m pip install -r requirements.txt from R14. Copy threshold15.py and plot_threshold.py into a working copy of R14. From that directory run:

    python threshold15.py
    python plot_threshold.py

threshold15.py loads the original choice fit and allocation routine. The first 1,000 paired simulations are checked against paired13.csv (2,000 policy outcomes). Seeds 1000 through 5999 are a separate Monte Carlo check of the timed-versus-fixed contrast only. All simulations use estimated preferences, the 2024 joint outage, four rounds and 20% standby capacity. Input geography is initialized but the distance penalty is off.

loss15.csv: each row is one seed and policy. R50 protects half the category quota, release protects all in round one then pools. Loss is in metric tonnes. In threshold15.csv the mean row uses tonnes and threshold rows use percentages. Differences and pointwise 95% Monte Carlo intervals are timed minus fixed, in tonnes or percentage points respectively. The 100 and 150 t checks are exploratory. Figure 7 is threshold.pdf. No external outage validation is implied.
