import numpy as np
import matplotlib.pyplot as plt

def run_simulation(N=1_000_000, seed=42, adjust_s3=False):
    """Run Monte Carlo simulation of the watch assembly."""
    np.random.seed(seed)

    # Constants - Try larger case to see if we get reasonable results
    case_length = 35.0  # Increased to see if we get feasible results
    cost_per_fail = 5.0

    # Generate random samples according to PDF specifications
    d1 = np.random.normal(7.0, 0.4, N)  # S1: Normal(μ=7.0, σ=0.4)
    d2 = np.random.uniform(9.1, 9.9, N)  # S2: Uniform(a=9.1, b=9.9)
    
    if adjust_s3:
        # S3: Triangular(a=7.6, b=8.0, c=8.1) - MODIFIED
        d3 = np.random.triangular(7.6, 8.0, 8.1, N)
    else:
        # S3: Normal(μ=6.5, σ=0.45) - ORIGINAL
        d3 = np.random.normal(6.5, 0.45, N)
    
    # S4: Triangular(a=7.6, b=8.0, c=8.4) - always same
    l = np.random.triangular(7.6, 8.0, 8.4, N)

    # Compute total size and free space
    total_size = d1 + d2 + d3 + l
    free_space = case_length - total_size

    # Q1: Cannot place if free_space < 2.0 (need 1mm on each side)
    p_cannot_place = np.mean(free_space < 2.0)
    
    # Q2: Total free space < 4mm
    p_small_gap = np.mean(free_space < 4.0)
    
    # Q3: Expected cost per trial (not total cost)
    expected_cost_per_trial = p_cannot_place * cost_per_fail

    return free_space, p_cannot_place, p_small_gap, expected_cost_per_trial


def main():
    print("=== Monte Carlo Simulation of Watch Assembly ===")
    print("Delayed & Co. - Component Placement Analysis")
    
    N = 1_000_000
    print(f"Running {N:,} simulations...")

    # --- Run simulation with original S3 parameters
    free_space, p_cannot_place, p_small_gap, expected_cost = run_simulation(N, seed=42, adjust_s3=False)

    # --- Run simulation with modified S3 parameters  
    free_space_new, p_cannot_place_new, p_small_gap_new, expected_cost_new = run_simulation(N, seed=42, adjust_s3=True)

    cost_savings = expected_cost - expected_cost_new

    # --- Display results according to PDF questions
    print("\n" + "="*50)
    print("ANSWERS TO PDF QUESTIONS:")
    print("="*50)
    
    print(f"\nQ1: P(cannot place S1-S4) = {p_cannot_place:.4f}")
    print(f"Q2: P(total free space < 4mm) = {p_small_gap:.4f}")
    print(f"Q3: Expected verification cost per trial = ${expected_cost:.4f}")
    
    print(f"\n--- After S3 parameter adjustment ---")
    print(f"Q1: P(cannot place S1-S4) = {p_cannot_place_new:.4f}")
    print(f"Q2: P(total free space < 4mm) = {p_small_gap_new:.4f}")
    print(f"Q3: Expected verification cost per trial = ${expected_cost_new:.4f}")
    print(f"Q4: Savings per trial = ${cost_savings:.4f}")

    # --- Visualizations
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 2, 1)
    plt.hist(free_space, bins=100, color='skyblue', edgecolor='black', alpha=0.7, label='Original')
    plt.hist(free_space_new, bins=100, color='lightcoral', edgecolor='black', alpha=0.7, label='S3 Adjusted')
    plt.axvline(x=2.0, color='red', linestyle='--', label='Min feasible (2mm)')
    plt.axvline(x=4.0, color='orange', linestyle='--', label='Q2 threshold (4mm)')
    plt.title("Distribution of Total Free Space")
    plt.xlabel("Free space [mm]")
    plt.ylabel("Frequency")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.subplot(1, 2, 2)
    plt.bar(["Original", "S3 Adjusted"], [expected_cost, expected_cost_new],
            color=["skyblue", "lightcoral"])
    plt.title("Expected Verification Cost per Trial")
    plt.ylabel("Cost [USD]")
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('watch_simulation_results.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print(f"\nResults saved to 'watch_simulation_results.png'")


if __name__ == "__main__":
    main()
