"""
Monte Carlo Integration Module
Calculates the integral of f(x) = 2x from 0 to 3.
"""

import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt

# --- Constants ---
DEFAULT_POINTS = 10000
SEED = 42

def test_function(x):
    """Linear function: f(x) = 2x"""
    return 2 * x

def monte_carlo_integral(func, a, b, points_count=DEFAULT_POINTS):
    """Approximates area using Monte Carlo method."""
    y_max = func(b)
    np.random.seed(SEED)
    
    x_rand = np.random.uniform(a, b, points_count)
    y_rand = np.random.uniform(0, y_max, points_count)
    
    under_curve = y_rand <= func(x_rand)
    rectangle_area = (b - a) * y_max
    estimate = (np.sum(under_curve) / points_count) * rectangle_area

    return estimate, x_rand, y_rand, under_curve

def run_analysis(a, b, func):
    # Calculate results
    quad_res, _ = spi.quad(func, a, b)
    mc_res, x_pts, y_pts, under_mask = monte_carlo_integral(func, a, b)

    # Print Report
    print(f"Analytical Result: {quad_res}")
    print(f"Monte Carlo Result: {mc_res}")

    # Visualization
    plt.figure(figsize=(10, 6))
    
    # 1. Plot the function line
    x_plot = np.linspace(a, b, 100)
    plt.plot(x_plot, func(x_plot), color='red', label='f(x) = 2x', linewidth=2)
    
    # 2. Plot the "Darts" (Green = Inside, Blue = Outside)
    plt.scatter(x_pts[under_mask], y_pts[under_mask], color='green', s=1, alpha=0.3, label='Points under curve')
    plt.scatter(x_pts[~under_mask], y_pts[~under_mask], color='blue', s=1, alpha=0.1, label='Points above curve')

    # Formatting
    plt.title(f"Monte Carlo Integration (n={DEFAULT_POINTS})")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend(loc='upper left')
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # CRITICAL: This ensures the window stays open
    print("Displaying plot... Please close the window to finish the script.")
    plt.show()

if __name__ == "__main__":
    run_analysis(0, 3, test_function)