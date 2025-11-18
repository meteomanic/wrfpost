# -*- coding: utf-8 -*-
"""
Created on Mon Aug 19 10:51:37 2024

@author: Raghu Nadimpalli

This code is to compute and store the WRF out data
into the regular netcdf file.

For more details: nadimpallirr@gmail.com

"""
import os
import warnings
warnings.filterwarnings('ignore')
import wrf
from netCDF4 import Dataset
import numpy as np
import xarray
import pandas as pd
import matplotlib.pyplot as plt
import cartopy.crs as crs
import cartopy.io.shapereader as shp
from cartopy.feature import ShapelyFeature
from wrf import (to_np, getvar, smooth2d, get_cartopy, cartopy_xlim, cartopy_ylim, latlon_coords)
import matplotlib as mpl
import argparse




### Load the wrfout data
wrfout = Dataset('wrfout_d01_2024-05-13_10.nc')

### Define variables
frame = wrf.ALL_TIMES
wspd_wdir10 = getvar(wrfout, 'wspd_wdir10', timeidx=frame)
wspd_wdir = getvar(wrfout, 'wspd_wdir', timeidx=frame)
pblh = getvar(wrfout, 'PBLH', timeidx=frame)
height = getvar(wrfout, 'height_agl', timeidx=frame)
u10 = getvar(wrfout, 'U10', timeidx=frame)
v10 = getvar(wrfout, 'V10', timeidx=frame)
T2 = getvar(wrfout, 'T2', timeidx=frame)
Q2M = getvar(wrfout, 'Q2M', timeidx=frame)
TD = getvar(wrfout, 'td', timeidx=frame)



