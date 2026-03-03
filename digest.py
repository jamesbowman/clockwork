import json
from shapely.geometry import shape

with open("combined-with-oceans-now.json") as f:
    data = json.load(f)

for feature in data["features"]:
  print(feature['properties']['tzid'])

zones = {feature['properties']['tzid']: shape(feature["geometry"])
         for feature in data["features"]}
