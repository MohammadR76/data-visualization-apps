from pathlib import Path
import pandas as pd
from dash import Dash, html, dcc
import plotly.express as px

app = Dash(__name__)

# file path
src_file = Path("EPA_fuel_economy_summary.csv")

# load data
df = pd.read_csv(src_file)

# plot
fig = px.histogram(
    df,
    x="fuelCost08",
    color="class_summary",
    nbins=40,
    labels={"fuelCost08": "Annual Fuel Cost ($)"},
    title="Vehicle Fuel Cost Distribution"
)

# layout
app.layout = html.Div([
    html.H1("Vehicle Energy Consumption Data"),
    html.P("Annual fuel cost distribution by vehicle class"),
    dcc.Graph(
        id="fuel-cost-histogram",
        figure=fig
    )
])

if __name__ == "__main__":
    app.run(debug=True)
