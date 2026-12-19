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

    for index, row in enumerate(reader):
        if index >= 1000:
            break

        try:
            lat = float(row[0])
            lon = float(row[1])
            bright = float(row[2])
            date = row[5]

        except (ValueError, IndexError):
            pass

        else:
            lats.append(lat)
            lons.append(lon)
            brightness.append(bright)
            dates.append(date)

data = [Scattergeo(
    lon=lons,
    lat=lats,
    text=dates,
    marker=dict(
        size=5,
        color=brightness,
        colorscale="Hot",
        reversescale=True,
        showscale=True,
        colorbar=dict(title="Brightness")
    )
)]

fig = Figure(data=data)
fig.update_layout(title="Global Fires")
fig.write_html("global_fires.html")
