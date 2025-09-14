#!/usr/bin/env python3

import osmnx as ox
import matplotlib.pyplot as plt
import geopandas as gpd


BG = "#000000"
ROAD = "#008e00"
WATER = "#005f00"
COAST = "#00aa00"

ox.settings.cache_folder = "./cache"
ox.settings.use_cache = True
# 1. Define the center point and the distance
place_name = 'Houston, Texas, USA'
point = ox.geocode(place_name)

# Set the distance in meters for a 100-mile square
distance_in_miles = 49.5
distance_in_meters = distance_in_miles * 1609.34

# 2. Download the street network and filter for highways
highway_types = ['motorway', 'motorway_link', 'trunk', 'trunk_link', 'primary', 'primary_link']
highway_types = "|".join(highway_types)
print("getting highways...")
G = ox.graph_from_point(point, dist=distance_in_meters, custom_filter=f'["highway"~"{highway_types}"]')

# 3. Download and filter for bodies of water from OSM
print("getting bodies of water...")
tags: dict[str, bool | str | list[str]] = {"natural": ["water", "coastline"], "waterway": ["river"]}
water: gpd.GeoDataFrame = ox.features_from_point(point, tags=tags, dist=distance_in_meters)

# --- MODIFICATION START ---
# Separate coastlines from other water features based on the 'natural' tag
coastlines = water[water['natural'] == 'coastline']
other_water = water[water['natural'] != 'coastline']

# Separate the other water features into polygons (lakes) and lines (rivers)
water_polygons = other_water[other_water.geometry.type.isin(['Polygon', 'MultiPolygon'])]
water_lines = other_water[other_water.geometry.type.isin(['LineString', 'MultiLineString'])]
# --- MODIFICATION END ---

# 5. Create the plot with the background color
print("plotting...")
fig, ax = plt.subplots(figsize=(10, 10), facecolor=BG)
ax.set_facecolor(BG)

# 6. Plot the water bodies first
water_polygons.plot(ax=ax, fc=WATER, ec=WATER, linewidth=0, zorder=1)
water_lines.plot(ax=ax, color=WATER, linewidth=.5, zorder=1)

# --- MODIFICATION START ---
# Plot the separated coastlines using the COAST color
coastlines.plot(ax=ax, color=COAST, linewidth=2, zorder=1)

# --- MODIFICATION END ---

# 7. Plot the highways last so they are on top of all water layers
ox.plot_graph(G,
              ax=ax,
              bgcolor='none',
              edge_color=ROAD,
              edge_linewidth=1,
              node_zorder=2,
              node_size=0,
              show=False,
              close=False)


# Clean up the axis
plt.axis('off')
plt.show()
