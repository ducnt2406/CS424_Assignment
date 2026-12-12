import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output
import plotly.graph_objects as go

df = pd.read_csv("data/Processed_UICLibraryData.csv")
df["occupancy_index"] = df.groupby("floor")["occupancy_count"].transform(lambda x: x / x.iloc[0] * 100)

# calc occupancy disparity between floors
disparity = df.pivot(
    index = "date",
    columns = "floor",
    values = "occupancy_count"
).reset_index()
disparity["disparity"] = abs(disparity["second"] - disparity["first"])

dates = df["date"].drop_duplicates().tolist()
date_options = [
    {"label": str(date), "value": date}
    for date in dates
]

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

    html.H2("Analyzer"),
    html.Div([
        html.Label("Day A"),
        dcc.Dropdown(
            id = "day-a",
            options = date_options,
            value = dates[0],
            clearable = False
        ),

        html.Label("Day B"),
        dcc.Dropdown(
            id = "day-b",
            options = date_options,
            value = dates[-1],
            clearable = False
        ),

        html.Div(id = "comparison-summary")
    ]),
    dcc.Graph(id = "trend-chart"),
    dcc.Graph(id = "disparity-chart"),
    dcc.Graph(id = "noise-chart")
])


@app.callback(
    Output("trend-chart", "figure"),
    Output("disparity-chart", "figure"),
    Output("noise-chart", "figure"),
    Output("comparison-summary", "children"),
    Input("metric", "value"),
    Input("floor", "value"),
    Input("day-a", "value"),
    Input("day-b", "value")
)

def update_charts(metric, floors, day_a, day_b):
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

    for day, label, symbol in [(day_a, "Day A", "diamond-open"),(day_b, "Day B", "square-open")]:
        selected = filtered[filtered["date"] == day]
        trend.add_trace(
            go.Scatter(
                x = selected["date"], y = selected[metric], mode = "markers",
                marker = {
                    "size": 18,
                    "symbol": symbol,
                    "line": {"width": 3}
                },
                name = label,
                hoverinfo = "skip"
            )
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


    first_a = df[
        (df["date"] == day_a) & (df["floor"] == "first")
    ]["occupancy_count"].iloc[0]

    first_b = df[
        (df["date"] == day_b) & (df["floor"] == "first")
    ]["occupancy_count"].iloc[0]

    second_a = df[
        (df["date"] == day_a) & (df["floor"] == "second")
    ]["occupancy_count"].iloc[0]

    second_b = df[
        (df["date"] == day_b) & (df["floor"] == "second")
    ]["occupancy_count"].iloc[0]

    first_change = first_b - first_a
    second_change = second_b - second_a

    first_pct = first_change / first_a * 100
    second_pct = second_change / second_a * 100

    disparity_a = abs(second_a - first_a)
    disparity_b = abs(second_b - first_b)
    disparity_change = disparity_b - disparity_a

    summary = html.Div([
        html.H3(f"{day_a} → {day_b}"),
        html.P(
            f"First floor: {first_a} → {first_b} "
            f"({first_change:+} people, {first_pct:+.1f}%)"
        ),
        html.P(
            f"Second floor: {second_a} → {second_b} "
            f"({second_change:+} people, {second_pct:+.1f}%)"
        ),
        html.P(
            f"Floor disparity: {disparity_a} → {disparity_b} "
            f"({disparity_change:+} people)"
        )
    ])
    return trend, disparity_chart, noise, summary


if __name__ == "__main__":
    app.run(debug = True)