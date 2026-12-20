from bokeh.plotting import figure, show
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.io import output_file

output_file("hover_example.html")

source = ColumnDataSource(data={
    "x": [1, 2, 3, 4],
    "y": [10, 20, 15, 30],
    "name": ["Product A", "Product B", "Product C", "Product D"]
})

p = figure(
    title="Product Sales",
    width=700,
    height=400,
    tools="pan,wheel_zoom,box_zoom,reset,save"
)

p.scatter(
    "x",
    "y",
    source=source,
    size=14,
    color="navy",
    alpha=0.7
)

hover = HoverTool(tooltips=[
    ("Product", "@name"),
    ("X", "@x"),
    ("Sales", "@y")
])

p.add_tools(hover)

show(p)