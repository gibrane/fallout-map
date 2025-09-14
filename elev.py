#!/usr/bin/env python3
import osmnx as ox
import matplotlib.pyplot as plt
import matplotlib.colors
import rasterio
import geopandas as gpd
import numpy as np
from os import path

cmap = matplotlib.colors.LinearSegmentedColormap.from_list("pipboy", ["black", "green"])

# import pdb; pdb.set_trace()
# map = np.ndarray((0, 10812*3))
# for long in ["97", "96", "95"]:
#     print(f"long {long}...")
#     map_layer = np.ndarray((10812, 0))
#     for lat in ["31", "30", "29"]:
#         print(f"lat {lat}...")
#         fpath = f"data/n{lat}w0{long}.tif"
#         data = ()
#         if (path.isfile(fpath)):
#             file = rasterio.open(fpath)
#             data = file.read()[0]
#         else:
#             data = np.full(shape=(10812, 10812), fill_value=-999999)
#         map_layer = np.concat((map_layer, data), axis=1)
#     map = np.concat((map, map_layer), axis=0)
data = ()
with rasterio.open("data/outputs/merged_image.tif") as dataset:
    data = dataset.read(out_shape=(dataset.count,
                                   dataset.height // 3,
                                   dataset.width // 3))

norm = matplotlib.colors.LogNorm(vmin=0.001, vmax=200)

plt.imshow(data[0], cmap=cmap, norm=norm)
print(data.shape)
plt.show()
