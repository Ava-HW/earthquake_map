
import requests
import geopandas as gpd
import matplotlib.pyplot as plt

from shapely.geometry import shape, box, Point

# --------------------------------
# 1. Download South Island data
# --------------------------------

url = (
    "https://services3.arcgis.com/fp1tibNcN9mbExhG/"
    "arcgis/rest/services/"
    "NZ_Coastlines_and_Islands_Polygons_Topo_1_50k/"
    "FeatureServer/0/query"
)

params = {
    "where": "1=1",
    "geometry": "166,-47,174,-40",
    "geometryType": "esriGeometryEnvelope",
    "inSR": 4326,
    "outSR": 2193,
    "spatialRel": "esriSpatialRelIntersects",
    "outFields": "*",
    "returnGeometry": "true",
    "f": "geojson"
}

response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()

if "error" in data:
    raise Exception(data["error"])

# Convert downloaded features into geometries
features = data["features"]

land = gpd.GeoDataFrame.from_features(
    features,
    crs="EPSG:2193"
)

print("Downloaded", len(land), "features")

# --------------------------------
# 2. Find the South Island
# --------------------------------

# The largest polygon in this geographical area
# should be the South Island mainland.

south_island = max(
    land.geometry,
    key=lambda geom: geom.area
)

# --------------------------------
# 3. Create the 16x16 grid
# --------------------------------

GRID_SIZE = 16

min_x, min_y, max_x, max_y = south_island.bounds
print(south_island.bounds)

cell_width = (max_x - min_x) / GRID_SIZE
cell_height = (max_y - min_y) / GRID_SIZE

grid = []

for row in range(GRID_SIZE):

    grid_row = []

    for col in range(GRID_SIZE):

        # Centre of this square
        x = min_x + (col + 0.5) * cell_width
        y = max_y - (row + 0.5) * cell_height

        # Check whether the centre is land
        point = Point(x, y)

        if south_island.covers(point):
            grid_row.append(1)
        else:
            grid_row.append(0)

    grid.append(grid_row)

# --------------------------------
# 4. Print the binary grid
# --------------------------------

print("\nSouth Island LED grid:\n")

for row in grid:
    print("".join(map(str, row)))

# --------------------------------
# 5. Visualise the grid
# --------------------------------

plt.figure(figsize=(8, 8))

plt.imshow(grid, cmap="Greens", vmin=0, vmax=1)

plt.xticks(range(16))
plt.yticks(range(16))

plt.grid(color="black", linewidth=0.5)

plt.title("South Island - 16x16 LED Grid")
plt.xlabel("Column")
plt.ylabel("Row")

plt.show()
