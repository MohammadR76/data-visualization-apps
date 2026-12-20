from bokeh.plotting import figure
from bokeh.models import Slider, ColumnDataSource
from bokeh.layouts import column
from bokeh.io import curdoc

source = ColumnDataSource(data={
    "x": [1, 2, 3, 4],
    "y": [1, 4, 9, 16]
})

p = figure(title="Bokeh Server App")
p.line("x", "y", source=source, line_width=2)

slider = Slider(start=1, end=10, value=1, step=1, title="Multiplier")


def update(attr, old, new):
    x = source.data["x"]
    y = [value * new for value in x]
    source.data = {
        "x": x,
        "y": y
    }


slider.on_change("value", update)

curdoc().add_root(column(slider, p))
curdoc().title = "My Bokeh App"
