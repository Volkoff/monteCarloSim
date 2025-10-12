import numpy as np
from scipy.stats import norm, uniform, triang
import matplotlib.pyplot as plt

# Set parameters
n = 10000  # Number of simulations (matching your Arena trials)
np.random.seed(42)  # For reproducibility

# Generate random samples
d1 = norm.rvs(7.0, 0.4, size=n)
d2 = uniform.rvs(9.1, 0.8, size=n)  # Range 9.1 to 9.9
d3 = norm.rvs(6.5, 0.45, size=n)
l = triang.rvs((8.0 - 7.6)/(8.4 - 7.6), loc=7.6, scale=8.4 - 7.6, size=n)
sum_di = d1 + d2 + d3 + l - 2.0 - 1.5
free_space = 30 - sum_di

# Calculations for original
not_fit = (sum_di > 28)
prob_not_fit = np.mean(not_fit)
prob_free_less_4 = np.mean(free_space < 4)
cost_original = prob_not_fit * 5

# New distribution for l (S3 adjustment for task 4)
l_new = triang.rvs((8.0 - 7.6)/(8.1 - 7.6), loc=7.6, scale=8.1 - 7.6, size=n)
sum_new = d1 + d2 + d3 + l_new - 2.0 - 1.5
not_fit_new = (sum_new > 28)
prob_not_fit_new = np.mean(not_fit_new)
cost_new = prob_not_fit_new * 5

# Results
print(f"1. Probability cannot fit (original): {prob_not_fit:.4f}")
print(f"2. Probability total free space < 4mm (original): {prob_free_less_4:.4f}")
print(f"3. Expected wasted cost per verification (original): {cost_original:.4f} USD")
print(f"   Mean sum (original): {np.mean(sum_di):.4f} mm")
print(f"   Mean free space (original): {np.mean(free_space):.4f} mm")

print(f"\n4. New probability cannot fit: {prob_not_fit_new:.4f}")
print(f"   New expected wasted cost per verification: {cost_new:.4f} USD")
print(f"   Difference in expected wasted cost: {cost_original - cost_new:.4f} USD")
print(f"   Mean sum (new): {np.mean(sum_new):.4f} mm")

# Line graph showing cost comparison and savings
plt.figure(figsize=(12, 8))

# Create subplot for cost comparison
plt.subplot(2, 1, 1)
trials = range(1, n+1)
# Calculate cumulative costs over trials
cumulative_cost_original = np.cumsum(not_fit) * 5 / trials
cumulative_cost_new = np.cumsum(not_fit_new) * 5 / trials
cumulative_savings = cumulative_cost_original - cumulative_cost_new

plt.plot(trials, cumulative_cost_original, label='Original Expected Cost (USD)', color='red', linewidth=2)
plt.plot(trials, cumulative_cost_new, label='New Expected Cost (S3 Adjusted)', color='green', linewidth=2)
plt.plot(trials, cumulative_savings, label='Cumulative Savings (USD)', color='blue', linewidth=2, linestyle='--')
plt.title('Cost Comparison: Original vs S3 Adjusted Scenario')
plt.xlabel('Number of Monte Carlo Trials')
plt.ylabel('Expected Cost per Verification (USD)')
plt.legend()
plt.grid(True, alpha=0.3)

# Add final values as text
plt.text(0.02, 0.98, f'Final Original Cost: ${cost_original:.4f}', 
         transform=plt.gca().transAxes, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='red', alpha=0.3))
plt.text(0.02, 0.88, f'Final New Cost: ${cost_new:.4f}', 
         transform=plt.gca().transAxes, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='green', alpha=0.3))
plt.text(0.02, 0.78, f'Total Savings: ${cost_original - cost_new:.4f}', 
         transform=plt.gca().transAxes, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='blue', alpha=0.3))

# Second subplot showing the difference over time
plt.subplot(2, 1, 2)
plt.plot(trials, cumulative_savings, label='Cumulative Savings', color='purple', linewidth=3)
plt.axhline(y=0, color='black', linestyle='-', alpha=0.5)
plt.title('Cumulative Savings from S3 Adjustment Over Time')
plt.xlabel('Number of Monte Carlo Trials')
plt.ylabel('Cumulative Savings (USD)')
plt.legend()
plt.grid(True, alpha=0.3)

# Add final savings value
plt.text(0.02, 0.98, f'Final Cumulative Savings: ${cost_original - cost_new:.4f}', 
         transform=plt.gca().transAxes, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='purple', alpha=0.3))

plt.tight_layout()
plt.savefig('cost_savings_line_graph.png', dpi=300, bbox_inches='tight')
plt.show()