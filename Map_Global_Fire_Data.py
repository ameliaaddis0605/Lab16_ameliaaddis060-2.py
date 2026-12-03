import plotly.express as ex
import csv
from plotly.graph_objects import Scattergeo, Figure

lons = []
lats = []
brightness = []
dates = []

with open("world_fires_1_day.csv") as f:
    reader = csv.reader(f)
    header_row = next(reader)
    print(header_row)
