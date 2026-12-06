import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("data/Processed_UICLibraryData.csv")
df["occupancy_index"] = df.groupby("floor")["occupancy_count"].transform(lambda x: x / x.iloc[0] * 100)

# calc occupancy disparity between floors
disparity = df.pivot(
    index = "date",
    columns = "floor",
    values = "occupancy_count"
).reset_index()

disparity["disparity"] = abs(disparity["second"] - disparity["first"])

app = Dash(__name__)
app.layout = html.Div([
    html.H1("UIC Library Occupancy Dashboard"),
    html.Label("Metric"),
    dcc.Dropdown(
        id = "metric",
        options=[
            {"label": "Raw occupancy", "value": "occupancy_count"},
            {"label": "Occupancy index", "value": "occupancy_index"}
        ],
        value = "occupancy_count",
        clearable = False
    ),

    html.Br(),
    html.Label("Floor"),
    dcc.Checklist(
        id = "floor",
        options=[
            {"label": "First floor", "value": "first"},
            {"label": "Second floor", "value": "second"}
        ],
        value = ["first", "second"],
        inline = True
    ),

    dcc.Graph(id = "trend-chart"),
    dcc.Graph(id = "disparity-chart"),
    dcc.Graph(id = "noise-chart")
])


@app.callback(
    Output("trend-chart", "figure"),
    Output("disparity-chart", "figure"),
    Output("noise-chart", "figure"),
    Input("metric", "value"),
    Input("floor", "value")
)

def update_charts(metric, floors):
    filtered = df[df["floor"].isin(floors)]
    if metric == "occupancy_count":
        y_label = "Occupancy count"
    else:
        y_label = "Occupancy index (Monday = 100)"

    # 1st chart
    trend = px.line(
        filtered,
        x = "date",
        y = metric,
        color = "floor",
        markers = True,
        title = "Occupancy Across Days",
        labels = {
            metric: y_label,
            "date": "Date",
            "floor": "Floor"
        },
        hover_data = {
            "date": True,
            "occupancy_count": True,
            "occupancy_index": ":.1f",
            "noise_level": True
        }
    )

    # 2nd chart
    if "first" in floors and "second" in floors:
        disparity_chart = px.bar(
            disparity,
            x = "date",
            y = "disparity",
            title = "Occupancy Disparity Between Floors",
            labels = {
                "date": "Date",
                "disparity": "Difference in occupants"
            },
            text = "disparity"
        )
    else:
        disparity_chart = px.bar(title = "Occupancy Disparity Between Floors")
        disparity_chart.add_annotation(
            text = "Select both floors to view disparity",
            x = 0.5,
            y = 0.5,
            showarrow = False,
            xref = "paper",
            yref = "paper"
        )

    # 3rd chart
    noise = px.scatter(
        filtered,
        x = "noise_level",
        y = metric,
        color = "floor",
        title = "Occupancy and Noise Level",
        labels = {
            metric: y_label,
            "noise_level": "Noise level",
            "floor": "Floor"
        },
        hover_data = {
            "date": True,
            "noise_level": True,
            "occupancy_count": True,
            "occupancy_index": ":.1f"
        }
    )
    return trend, disparity_chart, noise

if __name__ == "__main__":
    app.run(debug = True)