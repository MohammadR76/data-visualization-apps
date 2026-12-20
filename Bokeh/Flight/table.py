import pandas as pd
from bokeh.models import ColumnDataSource, TabPanel
from bokeh.models.widgets import TableColumn, DataTable


def table_tab(data):

    summary = data.groupby("name")["arr_delay"].describe()

    summary["mean"] = summary["mean"].round(1)
    summary["std"] = summary["std"].round(1)

    summary = summary.reset_index()

    source = ColumnDataSource(summary)

    columns = [
        TableColumn(field="name", title="Airline"),
        TableColumn(field="count", title="Number of Flights"),
        TableColumn(field="mean", title="Mean Delay"),
        TableColumn(field="std", title="Delay Std"),
        TableColumn(field="min", title="Min Delay"),
        TableColumn(field="25%", title="25%"),
        TableColumn(field="50%", title="Median (50%)"),
        TableColumn(field="75%", title="75%"),
        TableColumn(field="max", title="Max Delay"),
    ]

    table = DataTable(
        source=source,
        columns=columns,
        width=1000,
        height=400,
        autosize_mode="force_fit"
    )

    return TabPanel(child=table, title="Delay Summary Table")
