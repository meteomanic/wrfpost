# -*- coding: utf-8 -*-
"""
Created on Fri Sep 13 10:44:10 2024

@author: HP
"""

import numpy as np

# Generate random forecasted temperature data and observed data
np.random.seed(42)  # For reproducibility

# Generate two sets of forecasted temperature data (Forecast A and Forecast B)
forecast_a = np.random.normal(loc=25, scale=2, size=100)  # Forecast A temperatures
forecast_b = np.random.normal(loc=24, scale=2, size=100)  # Forecast B temperatures

# Generate observed temperature data
observed = np.random.normal(loc=24.5, scale=1.5, size=100)  # Observed temperatures

# Calculate the absolute bias for each forecast
abs_bias_a = np.abs(forecast_a - observed)
abs_bias_b = np.abs(forecast_b - observed)

# Calculate the mean absolute bias for both forecasts
mean_abs_bias_a = np.mean(abs_bias_a)
mean_abs_bias_b = np.mean(abs_bias_b)

# Calculate the improvement parameter based on absolute bias
improvement_parameter_absolute = (1 - mean_abs_bias_b / mean_abs_bias_a) * 100

print(f"Mean Absolute Bias of Forecast A: {mean_abs_bias_a:.2f}°C")
print(f"Mean Absolute Bias of Forecast B: {mean_abs_bias_b:.2f}°C")
print(f"Improvement Parameter (Absolute Bias): {improvement_parameter_absolute:.2f}%")
