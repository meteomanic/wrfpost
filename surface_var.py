# -*- coding: utf-8 -*-
"""
Created on Mon Aug 19 11:16:50 2024

@author: Raghu Nadimpalli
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

## Constants to be used in the computations
z_levels = 30
pi = 3.14159265359
gravit = 9.82
karman = 0.4
za=2.53*10**8*1000
zb=5.42*10**3
e=0.622
KELVIN = 273.15
R=287.05
a=0.0065
c=0.12
Neighbours_points_to_consider = 32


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





