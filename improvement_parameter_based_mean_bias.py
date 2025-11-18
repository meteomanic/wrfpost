# -*- coding: utf-8 -*-
"""
Created on Fri Sep 13 10:41:14 2024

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

# Calculate the bias for each forecast
bias_a = forecast_a - observed
bias_b = forecast_b - observed

# Calculate the mean bias for both forecasts
mean_bias_a = np.mean(bias_a)
mean_bias_b = np.mean(bias_b)

# Calculate the improvement parameter
improvement_parameter = (1 - abs(mean_bias_b) / abs(mean_bias_a)) * 100

mean_bias_a, mean_bias_b, improvement_parameter
