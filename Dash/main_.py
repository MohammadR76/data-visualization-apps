from pathlib import Path
import pandas as pd

from dash import Dash, html, dcc, Input, Output, dash_table
import dash_bootstrap_components as dbc
import plotly.express as px

# -------------------
# Load data
# -------------------

src_file = Path("EPA_fuel_economy_summary.csv")
df = pd.read_csv(src_file)

df["year"] = df["year"].astype(int)

min_year = int(df["year"].min())
max_year = int(df["year"].max())
all_years = sorted(df["year"].unique())

transmission_types = sorted(df["transmission"].dropna().unique())

data_table_cols = [
    "make",
    "model",
    "year",
    "transmission",
    "drive",
    "class_summary",
    "cylinders",
    "displ",
    "fuelCost08",
]

# -------------------
# App
# -------------------

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
)

# -------------------
# Layout
# -------------------

app.layout = dbc.Container(

    [

        dbc.Row(
            dbc.Col(
                html.H1("Fuel Cost Analysis Dashboard"),
                width=12
            ),
            className="mb-4"
        ),

        # Filters
        dbc.Row(

            [

                dbc.Col(
                    [
                        html.Label("Year Range"),

                        dcc.RangeSlider(
                            id="year-slider",
                            min=min_year,
                            max=max_year,
                            value=[min_year, max_year],
                            marks={int(y): str(y) for y in all_years},
                            step=None,
                        ),
                    ],
                    md=6
                ),

                dbc.Col(
                    [
                        html.Label("Transmission"),

                        dcc.Dropdown(
                            id="transmission-list",
                            options=[{"label": i, "value": i} for i in transmission_types],
                            value=transmission_types,
                            multi=True
                        ),
                    ],
                    md=4
                ),

                dbc.Col(
                    [
                        html.Br(),

                        dbc.Button(
                            "Reset",
                            id="reset",
                            color="primary",
                            n_clicks=0
                        ),
                    ],
                    md=2
                )

            ],
            className="mb-4"
        ),

        # Graphs
        dbc.Row(

            [

                dbc.Col(
                    dcc.Graph(id="histogram"),
                    md=6
                ),

                dbc.Col(
                    dcc.Graph(id="scatter"),
                    md=6
                ),

            ]

        ),

        html.Hr(),

        html.H4(id="selected_count"),

        dash_table.DataTable(
            id="data-table",

            columns=[{"name": i, "id": i} for i in data_table_cols],

            page_size=10,

            sort_action="native",
            filter_action="native",

            style_table={"overflowX": "auto"},

            style_cell={
                "textAlign": "left",
                "padding": "8px",
                "fontFamily": "Arial",
            },

            style_header={
                "backgroundColor": "#f1f1f1",
                "fontWeight": "bold",
            },
        ),

    ],

    fluid=True,
)

# -------------------
# Callback
# -------------------

@app.callback(

    Output("histogram", "figure"),
    Output("scatter", "figure"),
    Output("data-table", "data"),
    Output("selected_count", "children"),

    Input("year-slider", "value"),
    Input("transmission-list", "value"),
    Input("scatter", "selectedData"),
    Input("reset", "n_clicks"),

)
def update_dashboard(year_range, transmission_list, selectedData, n_clicks):

    filtered_df = df[
        df["year"].between(year_range[0], year_range[1]) &
        df["transmission"].isin(transmission_list)
    ]

    fig_hist = px.histogram(
        filtered_df,
        x="fuelCost08",
        color="class_summary",
        nbins=40,
        title="Fuel Cost Distribution",
    )

    fig_scatter = px.scatter(
        filtered_df,
        x="displ",
        y="fuelCost08",
        color="class_summary",
        hover_data=["make", "model", "year"],
        custom_data=[filtered_df.index],
        title="Engine Size vs Fuel Cost",
    )

    fig_scatter.update_layout(clickmode="event+select")

    if selectedData and len(selectedData["points"]) > 0:

        index_list = [p["customdata"][0] for p in selectedData["points"]]

        table_df = df.loc[index_list]

        label = f"Showing {len(index_list)} selected vehicles"

    else:

        table_df = filtered_df.head(10)

        label = "No selection — showing first 10 rows"

    return (
        fig_hist,
        fig_scatter,
        table_df[data_table_cols].to_dict("records"),
        label,
    )


# -------------------
# Run
# -------------------

if __name__ == "__main__":
    app.run(debug=True)
