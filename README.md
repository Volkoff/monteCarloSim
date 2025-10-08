 Delayed & Co. Monte Carlo Study

 This project simulates placement feasibility of four critical watch components (S1–S4) inside a watch case (a=20 mm, b=30 mm), following the problem statement. It computes:

 - Q1: Probability that S1–S4 cannot be placed.
 - Q2: Probability total slack (both sides) < 4 mm.
 - Q3: Expected verification costs for rejected sets (USD 5 per rejected set).
 - Q4: Savings if S3 parameters are adjusted, including a comparison plot.

 Method: Monte Carlo simulation with reproducibility.

 Usage
 
 ```bash
 python simulate.py --runs 1000000 --seed 42 --plot
 ```
 
 Outputs numerical results and saves figures in ./outputs/.
 
 Distributions
 - d1 ~ Normal(mu=7.0, sigma=0.4)
 - d2 ~ Uniform(a=9.1, b=9.9)
 - d3 ~ Normal(mu=6.5, sigma=0.45)
 - l  ~ Triangular(a=7.6, b=8.0, c=8.4)
 - p1 = 2.0 (left side planned free space)
 - p2 = 1.5 (right side planned free space)
 
 Placement feasibility uses the tight layout (no gaps between components), extra gaps appear only at the sides.

