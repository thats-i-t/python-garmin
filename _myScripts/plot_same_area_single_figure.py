from matplotlib import pyplot as plt
from os import listdir
import os
from os.path import isfile, join
from load_file import load_file
import plotly.express as px
import numpy as np
import pandas as pd
import time

#####################################################################
## Settings
#####################################################################
folder = '/../_database_oli/'
NIterMax = 999
#####################################################################

basefolder = os.path.dirname(os.path.realpath(__file__))
files = [join(basefolder + folder, f) for f in listdir(basefolder + folder) \
    if isfile(join(basefolder + folder, f)) and join(basefolder + folder, f).endswith(".tcx")]

all_coords = pd.DataFrame(columns=['Latitude','Longitude'])  # Create empty DataFrame with same columns

cntIter = 0
for file in files:
    
    cntIter = cntIter+1
    if cntIter > NIterMax:
        break
    
    df = load_file(file)
    if df is False:
        print("Loaded df is invalid")
        continue    
    # if df['Sport'][1] != 'Running':
    #     continue
    if not 'Longitude' in df.columns:
        continue
    
    lonDist = abs(np.mean(df['Longitude']) - 9.5)
    latDist = abs(np.mean(df['Latitude']) - 47.5)
    print("Lon Dist: " + str(lonDist))
    print("Lat Dist: " + str(latDist))
    if lonDist < 2 and latDist < 2:
                  
        print("File = " + file)
        # for index, row in df.iterrows():
        #     all_coords = pd.concat([all_coords, pd.DataFrame([row])], ignore_index=True)
        all_coords = pd.concat([all_coords, df.iloc[::25]], ignore_index=True)
        
fig = px.scatter_mapbox(
    lat=all_coords['Latitude'],
    lon=all_coords['Longitude']
)
centerLat = np.mean(all_coords['Latitude'])
centerLon = np.mean(all_coords['Longitude'])
dx = abs(min(all_coords['Latitude']) - max(all_coords['Latitude']))
dy = abs(min(all_coords['Longitude']) - max(all_coords['Longitude']))
max_bound = max(dx, dy) * 111
zoom = 13 - np.log(max_bound)
fig.update_layout(
    mapbox_style="open-street-map",
    mapbox_center={"lat": centerLat, "lon": centerLon},
    mapbox_zoom=zoom
)
fig.update_layout(height=500, margin={"r":0,"t":0,"l":0,"b":0})
fig.show()

while True:
    time.sleep(10)
