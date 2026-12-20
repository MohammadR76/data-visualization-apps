import numpy as np
import pandas as pd

from bokeh.models import (
    TabPanel,
    CheckboxGroup,
    Slider,
    RangeSlider,
    ColumnDataSource,
    HoverTool
)

from bokeh.palettes import Category20
from bokeh.plotting import figure
from bokeh.layouts import column, row


def hist_tab(data):

    colors = Category20[20]

    def make_dataset(selected_airlines, start=-60, end=120, bin_width=10):

        dfs = []
        r = end - start

        color_map = {
            name: colors[i % len(colors)]
            for i, name in enumerate(selected_airlines)
        }

        for airline in selected_airlines:

            subset = data[data["name"] == airline]

            hist, edges = np.histogram(
                subset["arr_delay"],
                bins=int(r / bin_width),
                range=(start, end)
            )

            total = hist.sum()
            proportions = hist / total if total > 0 else hist

            df = pd.DataFrame({
                "proportion": proportions,
                "left": edges[:-1],
                "right": edges[1:],
            })

            df["airline"] = airline
            df["color"] = color_map[airline]
            df["interval"] = [
                f"{l} to {r} min"
                for l, r in zip(df["left"], df["right"])
            ]

            dfs.append(df)

        if not dfs:
            return ColumnDataSource({
                "proportion": [],
                "left": [],
                "right": [],
                "airline": [],
                "color": [],
                "interval": []
            })

        dataset = pd.concat(dfs)

        return ColumnDataSource(dataset)

    def make_plot(src):

        p = figure(
            width=700,
            height=500,
            title="Flight Arrival Delay Distribution"
        )

        p.quad(
            source=src,
            top="proportion",
            bottom=0,
            left="left",
            right="right",
            color="color",
            fill_alpha=0.7,
            legend_field="airline"
        )

        hover = HoverTool(
            tooltips=[
                ("Airline", "@airline"),
                ("Interval", "@interval"),
                ("Proportion", "@proportion")
            ]
        )

        p.add_tools(hover)

        p.xaxis.axis_label = "Arrival Delay (minutes)"
        p.yaxis.axis_label = "Proportion"

        p.legend.click_policy = "hide"

        return p

    def update(attr, old, new):

        selected = [checkbox.labels[i] for i in checkbox.active]

        new_src = make_dataset(
            selected,
            range_slider.value[0],
            range_slider.value[1],
            slider.value
        )

        src.data = dict(new_src.data)

    airlines = sorted(data["name"].unique())

    checkbox = CheckboxGroup(labels=airlines, active=[0, 1])
    checkbox.on_change("active", update)

    slider = Slider(
        start=1,
        end=60,
        step=1,
        value=10,
        title="Histogram Bin Width (minutes)"
    )
    slider.on_change("value", update)

    range_slider = RangeSlider(
        start=-60,
        end=180,
        value=(-60, 120),
        step=5,
        title="Delay Range (minutes)"
    )
    range_slider.on_change("value", update)

    initial = [checkbox.labels[i] for i in checkbox.active]

    src = make_dataset(initial)

    plot = make_plot(src)

    controls = column(checkbox, slider, range_slider)

    layout = row(controls, plot)

    return TabPanel(child=layout, title="Histogram")
