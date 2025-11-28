import plotly.express as px
from plots.helpers.divide import add_east_west_divide_lines
from data.europe import EUROPE_BLOCKS, EUROPE_REGIONS

def death_rate_figure(df):

    fig = px.scatter_geo(
        df[~(df["Country"].isin(EUROPE_BLOCKS.keys()) | df["Country"].isin(EUROPE_REGIONS.keys()))],
        lon= "lon",
        lat= "lat",
        color="Death Rate (%)",
        size="Total Cases",
        hover_name="Country",
        projection="natural earth",
        color_continuous_scale="Reds",
        size_max=40
    )

    fig.update_traces(
        hovertemplate=(
            "<b>%{hovertext}</b><br><br>"
            "<b>Total Reported Cases:</b> %{customdata[0]:,}<br>"
            "<b>Total Reported COVID Deaths:</b> %{customdata[1]:,}<br>"
            "<b>COVID Death Rate:</b> %{customdata[2]:.3f}%"
            "<extra></extra>"
        ),
        customdata=df[[
            "Total Cases",
            "Total Deaths",
            "Death Rate (%)"
        ]]
    )

    add_east_west_divide_lines(fig)

    fig.update_geos(
        lataxis_range=[34, 72],
        lonaxis_range=[-15, 40],
        resolution=110,
        fitbounds="locations"

    )

    fig.update_layout(
        height=550,
        margin=dict(l=0, r=0, t=0, b=0),   

        legend=dict(
            orientation="h",
            x=0.5,
            y=0.86,                
            xanchor="center",
            yanchor="bottom",
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="black", size=14)
        ),

        coloraxis_colorbar=dict(
            orientation="h",
            x=0.5,
            y=1.08,               
            xanchor="center",
            yanchor="top",
            thickness=14,
            len=0.85,
            title_side="top",
            title="Death Rate (%)",
        ),

        annotations=[dict(
            x=0.5,
            y=0.88,                     
            xref="paper",
            yref="paper",
            text="Bubble size = reported cases",
            showarrow=False,
            font=dict(size=14, color="#FF7F7F")
        )]
    )

    return fig
