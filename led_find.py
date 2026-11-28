from pyproj import Transformer
import csv

map = []

with open("map_outline.txt", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    
    # Optional: capture and skip the header row
    header = next(reader)
    
    for row in reader:
        map.append(row)

transformer = Transformer.from_crs(
    "EPSG:4326",   # latitude/longitude
    "EPSG:2193",   # NZTM2000
    always_xy=True
)
# min x, min y, max x, max y of south island box
min_x = 1089971.000789
min_y = 4823127.23792706
max_x = 1710617.32229852
max_y = 5516919.25849564

# get latitude and longitude of earthquake
latitude = float(input())
longitude = float(input())

# convert lat and long to NZTM 2000
x, y = transformer.transform(longitude, latitude)

# find which led should be lit up
column = int((x - min_x) / (max_x - min_x) * 16)
row = int((y - min_y) / (max_y - min_y) * 16)

print(column, row)

for i in range(len(map)):
    for j in range(len(map[i][0])):
        if(i == 15 - row and j == column):
            print("", end = "🔴")
            continue
        if(map[i][0][j] == '1'):
            print('🟢', end = "")
        elif(map[i][0][j] == '0'):
            print('🔵', end = "")
    print()

