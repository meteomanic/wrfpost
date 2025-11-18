# -*- coding: utf-8 -*-
"""
Created on Fri Sep 13 10:58:43 2024

@author: HP
"""

import numpy as np
import xarray as xr
import matplotlib.pyplot as plt
from scipy.stats import ttest_rel

# Load NetCDF files
forecast_a = xr.open_dataset('forecast_a.nc')['temperature']  # Replace 'temperature' with the actual variable name
forecast_b = xr.open_dataset('forecast_b.nc')['temperature']
observed = xr.open_dataset('observed.nc')['temperature']

# Compute the biases
bias_a = forecast_a - observed
bias_b = forecast_b - observed

# Mean Bias
mean_bias_a = bias_a.mean().item()
mean_bias_b = bias_b.mean().item()

# Absolute Bias
abs_bias_a = np.abs(bias_a)
abs_bias_b = np.abs(bias_b)
mean_abs_bias_a = abs_bias_a.mean().item()
mean_abs_bias_b = abs_bias_b.mean().item()

# Mean Absolute Deviation (MAD)
mad_a = abs_bias_a.mean().item()
mad_b = abs_bias_b.mean().item()

# Root Mean Square Deviation (RMSD)
rmsd_a = np.sqrt(((forecast_a - observed) ** 2).mean()).item()
rmsd_b = np.sqrt(((forecast_b - observed) ** 2).mean()).item()

# Improvement Parameters
improvement_mean_bias = (1 - abs(mean_bias_b) / abs(mean_bias_a)) * 100
improvement_abs_bias = (1 - mean_abs_bias_b / mean_abs_bias_a) * 100
improvement_mad = (1 - mad_b / mad_a) * 100
improvement_rmsd = (1 - rmsd_b / rmsd_a) * 100

# Paired t-tests for significance at 95% confidence level
t_mean_bias, p_mean_bias = ttest_rel(bias_a, bias_b)
t_abs_bias, p_abs_bias = ttest_rel(abs_bias_a, abs_bias_b)
t_mad, p_mad = ttest_rel(abs_bias_a, abs_bias_b)
t_rmsd, p_rmsd = ttest_rel((forecast_a - observed) ** 2, (forecast_b - observed) ** 2)

# Check if p-values are less than 0.05 for 95% confidence
significance_level = 0.05
significance_results = [p_mean_bias < significance_level, p_abs_bias < significance_level, p_mad < significance_level, p_rmsd < significance_level]

# Plot the results
metrics = ['Mean Bias', 'Absolute Bias', 'MAD', 'RMSD']
forecast_a_metrics = [mean_bias_a, mean_abs_bias_a, mad_a, rmsd_a]
forecast_b_metrics = [mean_bias_b, mean_abs_bias_b, mad_b, rmsd_b]
improvement_params = [improvement_mean_bias, improvement_abs_bias, improvement_mad, improvement_rmsd]

fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(len(metrics))
width = 0.35  # the width of the bars

ax.bar(x - width/2, forecast_a_metrics, width, label='Forecast A', color='blue', alpha=0.7)
ax.bar(x + width/2, forecast_b_metrics, width, label='Forecast B', color='orange', alpha=0.7)

for i in range(len(metrics)):
    ax.text(i - width/2, forecast_a_metrics[i] + 0.05, f"{forecast_a_metrics[i]:.2f}", ha='center', va='bottom')
    ax.text(i + width/2, forecast_b_metrics[i] + 0.05, f"{forecast_b_metrics[i]:.2f}", ha='center', va='bottom')
    ax.text(i, max(forecast_a_metrics + forecast_b_metrics) + 0.2, f"Improvement: {improvement_params[i]:.2f}%", ha='center', va='bottom', fontsize=9)

    # Add significance annotation
    if significance_results[i]:
        ax.text(i, max(forecast_a_metrics + forecast_b_metrics) + 0.4, '*', ha='center', va='bottom', fontsize=14, color='red')

ax.set_xlabel('Metrics')
ax.set_ylabel('Values')
ax.set_title('Comparison of Forecasts with Improvement Parameters and Significance')
ax.set_xticks(x)
ax.set_xticklabels(metrics)
ax.legend()

plt.tight_layout()

# Save the plot to PNG format
plt.savefig('forecast_comparison_with_significance.png', dpi=300)
plt.show()
