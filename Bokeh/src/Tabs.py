from bokeh.plotting import figure, show
from bokeh.models import TabPanel, Tabs

p1 = figure(title="Line Chart")
p1.line([1, 2, 3], [10, 20, 15])

p2 = figure(title="Scatter Chart")
p2.scatter([1, 2, 3], [10, 20, 15], size=12)

tab1 = TabPanel(child=p1, title="Line")
tab2 = TabPanel(child=p2, title="Scatter")

tabs = Tabs(tabs=[tab1, tab2])

show(tabs)
