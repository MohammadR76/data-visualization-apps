from bokeh.plotting import figure
from bokeh.models import ColumnDataSource, Slider
from bokeh.layouts import column
from bokeh.io import curdoc

x = [1, 2, 3, 4, 5]

source = ColumnDataSource(data={
    "x": x,
    "y": [i ** 2 for i in x]
})

p = figure(
    title="Interactive Bokeh Dashboard",
    width=700,
    height=400
)

p.line("x", "y", source=source, line_width=3)
p.scatter("x", "y", source=source, size=10)

slider = Slider(
    start=1,
    end=5,
    value=2,
    step=1,
    title="Power"
)


def update(attr, old, new):
    source.data = {
        "x": x,
        "y": [i ** new for i in x]
    }


slider.on_change("value", update)

curdoc().add_root(column(slider, p))
curdoc().title = "Power Dashboard"
