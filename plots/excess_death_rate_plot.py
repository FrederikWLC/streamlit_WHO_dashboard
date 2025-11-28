from data.europe import EUROPE_BLOCKS, EUROPE_REGIONS
import plotly.express as px
import numpy as np
import pandas as pd

from plots.helpers.divide import add_east_west_divide_lines

def excess_death_rate_figure(df):

    df = df.copy()

    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    df = df[df["Over-/Under-Reporting Index (%)"].notna()]

    df["Over-/Under-Reporting Index (%)"] = df["Over-/Under-Reporting Index (%)"].fillna(0)

    metric = "Over-/Under-Reporting Index (%)"
    df[metric] = pd.to_numeric(df[metric], errors="coerce")

    color_scale = [
        (0.0, "#d62728"), 
        (0.5, "#ffffff"),
        (1.0, "#1f77b4")
    ]

    df_filtered = df[~(df["Country"].isin(EUROPE_BLOCKS.keys()) | 
                    df["Country"].isin(EUROPE_REGIONS.keys()))]

    fig = px.scatter_geo(
        df_filtered,
        lon="lon",
        lat="lat",
        color=metric,
        size="Total Excess Deaths",
        hover_name="Country",
        projection="natural earth",
        color_continuous_scale=color_scale,
        color_continuous_midpoint=0,
        size_max=50
    )

    q05, q95 = df_filtered[metric].quantile([0.05, 0.95])
    m = max(abs(q05), abs(q95))

    fig.update_coloraxes(
        cmin=-m,
        cmax=m
    )

    fig.update_traces(
        hovertemplate=(
            "<b>%{hovertext}</b><br><br>"
            "<b>Total Excess Deaths:</b> %{customdata[0]:,.0f}<br>"
            "<b>Total Covid Deaths:</b> %{customdata[1]:,.0f}<br>"
            "<b>Over-/Under-Reporting Index:</b> %{customdata[2]:,.2f}%"
            "<extra></extra>"
        ),
        customdata=df_filtered[[
            "Total Excess Deaths",
            "Total Deaths",
            "Over-/Under-Reporting Index (%)"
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
        margin=dict(l=0, r=0, t=40, b=0),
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
            title="Over-/Under-Reporting Index (%)",
        ),

        annotations=[dict(
            x=0.5,
            y=0.88,                     
            xref="paper",
            yref="paper",
            text="Bubble size = excess deaths",
            showarrow=False,
            font=dict(size=14, color="#FF7F7F")
        )]
    )

    return fig
