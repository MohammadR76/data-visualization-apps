from bokeh.plotting import figure, show
from bokeh.models import ColumnDataSource, CustomJS

source = ColumnDataSource(data={
    "x": [1, 2, 3, 4],
    "y": [10, 20, 15, 30],
    "name": ["A", "B", "C", "D"]
})

p = figure(
    title="TapTool Example",
    tools="tap,reset",
    width=600,
    height=400
)

p.scatter("x", "y", source=source, size=15)

callback = CustomJS(args=dict(source=source), code="""
    const indices = source.selected.indices;
    if ([0 > 0) {
        const i = indices[0];
        alert("You clicked: " + source.data["name"][i]);
    }
""")

source.selected.js_on_change("indices", callback)

show(p)
