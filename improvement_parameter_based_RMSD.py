# -*- coding: utf-8 -*-
"""
Created on Fri Sep 13 10:46:27 2024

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

# Calculate the RMSD for each forecast
rmsd_a = np.sqrt(np.mean((forecast_a - observed) ** 2))
rmsd_b = np.sqrt(np.mean((forecast_b - observed) ** 2))

# Calculate the improvement parameter based on RMSD
improvement_parameter_rmsd = (1 - rmsd_b / rmsd_a) * 100

print(f"RMSD of Forecast A: {rmsd_a:.2f}°C")
print(f"RMSD of Forecast B: {rmsd_b:.2f}°C")
print(f"Improvement Parameter (RMSD): {improvement_parameter_rmsd:.2f}%")
