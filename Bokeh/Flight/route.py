import pandas as pd
from bokeh.models import TabPanel, Select, ColumnDataSource
from bokeh.plotting import figure
from bokeh.layouts import column, row
from bokeh.models import FixedTicker, CustomJSTickFormatter


def route_tab(data):

    def make_dataset(origin, dest):

        subset = data[(data["origin"] == origin) & (data["dest"] == dest)]

        airlines = sorted(subset["name"].unique())

        xs = []
        ys = []
        label_dict = {}

        for i, airline in enumerate(airlines):

            flights = subset[subset["name"] == airline]

            xs.extend(flights["arr_delay"].tolist())
            ys.extend([i] * len(flights))

            label_dict[i] = airline

        source = ColumnDataSource(data={"x": xs, "y": ys})

        return source, label_dict

    def make_plot(src, label_dict):

        ticker = list(label_dict.keys())

        p = figure(
            width=700,
            height=450,
            title="Flight Delay by Airline"
        )

        p.circle(
            x="x",
            y="y",
            source=src,
            size=8,
            color="steelblue",
            alpha=0.6
        )

        p.yaxis.ticker = FixedTicker(ticks=ticker)

        p.yaxis.formatter = CustomJSTickFormatter(code=f"""
            const labels = {label_dict};
            return labels[tick];
        """)

        p.xaxis.axis_label = "Arrival Delay (minutes)"
        p.yaxis.axis_label = "Airline"

        p.y_range.start = -1
        p.y_range.end = max(len(label_dict), 1)

        return p

    def update(attr, old, new):

        origin = origin_select.value
        dest = dest_select.value

        new_src, new_labels = make_dataset(origin, dest)

        src.data = dict(new_src.data)

        ticker = list(new_labels.keys())

        p.yaxis.ticker = FixedTicker(ticks=ticker)

        p.yaxis.formatter = CustomJSTickFormatter(code=f"""
            const labels = {new_labels};
            return labels[tick];
        """)

        p.y_range.end = max(len(new_labels), 1)

    origins = sorted(data["origin"].unique())
    dests = sorted(data["dest"].unique())

    origin_select = Select(
        title="Origin Airport",
        value=origins[0],
        options=origins
    )

    dest_select = Select(
        title="Destination Airport",
        value=dests[0],
        options=dests
    )

    src, labels = make_dataset(origin_select.value, dest_select.value)

    p = make_plot(src, labels)

    origin_select.on_change("value", update)
    dest_select.on_change("value", update)

    layout = row(column(origin_select, dest_select), p)

    return TabPanel(child=layout, title="Routes")
