import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import duckdb
import pandas as pd
import os

PARAMETER_UNITS = {
    "pm10": "µg/m³",
    "pm25": "µg/m³",
    "so2": "ppb",
    # Add more parameters and their units as needed
}

db_path = os.path.join(os.path.dirname(__file__), "..", "air_quality.db")

with duckdb.connect(db_path, read_only=True) as db_connection:
   df = db_connection.execute(
       "SELECT * FROM presentation.air_quality"
   ).fetchdf()
   daily_stats_df = db_connection.execute(
       "SELECT * FROM presentation.daily_air_quality_stats"
   ).fetchdf()
   latest_values_df = db_connection.execute(
       "SELECT * FROM presentation.latest_param_values_per_location"
   ).fetchdf()


def map_figure():
    
    
      latest_values_df.fillna(0, inplace=True)
      map_fig = px.scatter_map(
      latest_values_df,
      lat="lat",
      lon="lon",
      hover_name="location",
      hover_data={
            "lat":False,
            "lon":False,
            "datetime":True,
            "pm10":True,
            "pm25":True,
            "so2":True,
            },
            zoom=6.0
      )

      map_fig.update_layout(
          mapbox_style="open-street-map",
          height=800,
          title="Air Quality Monitoring Locations"
      )

      return map_fig


app = dash.Dash(__name__)

app.layout = html.Div([
    dcc.Tabs([
        dcc.Tab(
            label = "Sensor Locations",
            children=[dcc.Graph(id="map-view", figure=map_figure())]
        ),
        dcc.Tab(
            label="Parameter Plots",
            children=[
                dcc.Dropdown(
                    id="location-dropdown",
                    clearable=False,
                    multi=False,
                    searchable=True,
                    options=df["location"].unique(),
                    value=df["location"].unique()[0]
                ),
                dcc.Dropdown(
                    id="parameter-dropdown",
                    clearable=False,
                    multi=False,
                    searchable=True,
                    options=df["parameter"].unique(),
                    value=df["parameter"].unique()[0]
                ),
                dcc.DatePickerRange(
                    id="date-picker-range",
                    display_format="YYY-MM-DD",
                    start_date=daily_stats_df["measurement_date"].min(),
                    end_date=daily_stats_df["measurement_date"].max()
                ),
                dcc.Graph(id="line-plot"),
                dcc.Graph(id="box-plot")
                ]
        ),
        

    ])
])


@app.callback(
        [Output("line-plot", "figure"), Output("box-plot", "figure")],
        [
            Input("location-dropdown", "value"),
            Input("parameter-dropdown", "value"),
            Input("date-picker-range", "start_date"),
            Input("date-picker-range", "end_date"),

        ]
)
def update_plots(selected_location, selected_parameter, start_date, end_date):

    filtered_df = daily_stats_df[daily_stats_df["location"]== selected_location]
    filtered_df = filtered_df[filtered_df["parameter"]==selected_parameter]
    filtered_df=filtered_df[(filtered_df["measurement_date"]>=pd.to_datetime(start_date))& (filtered_df["measurement_date"]<=pd.to_datetime(end_date))]

    unit = PARAMETER_UNITS.get(selected_parameter, "")

    line_fig = px.line(
        filtered_df.sort_values(by="measurement_date"),
        x="measurement_date",
        y="average_value",
        title=f"Plot Over Time of {selected_parameter} Levels",
        labels={"average_value": f"Average Value ({unit})"}
    )

    box_fig = px.box(
        filtered_df.sort_values(by="weekday_number"),
        x="weekday",
        y="average_value",
        title=f"Distribution of {selected_parameter} Levels by Weekday",
        labels={"average_value": f"Average Value ({unit})"}
    )

    return line_fig, box_fig

if __name__ == "__main__":
   app.run(debug=True)










