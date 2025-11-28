import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_hex
from data.europe import EUROPE_REGIONS, EUROPE_BLOCKS

def excess_death_block_barplot_figure(df):

    blocks_df = df[df["Country"].isin(EUROPE_BLOCKS.keys())][["Country", "Over-/Under-Reporting Index (%)"]]
    blocks_df = blocks_df.sort_values("Over-/Under-Reporting Index (%)", ascending=False)

    vals = blocks_df["Over-/Under-Reporting Index (%)"]

    cmap = LinearSegmentedColormap.from_list(
        "custom_diverging",
        ["#d62728", "#ffffff", "#1f77b4"]
    )
    bar_colors = [to_hex(cmap(value)) for value in vals]

    fig, ax = plt.subplots(figsize=(5, 6)) 
    sns.barplot(
        data=blocks_df,
        x="Country",
        y="Over-/Under-Reporting Index (%)",
        palette=bar_colors,
        ax=ax
    )

    ax.set_title("Over-/Under-Reporting Index by Blocks")
    ax.set_xlabel("")
    ax.tick_params(axis="x", rotation=35)

    plt.tight_layout()
    return fig

def excess_death_subregion_barplot_figure(df):

    sub_df = df[df["Country"].isin(EUROPE_REGIONS.keys())][["Country", "Over-/Under-Reporting Index (%)"]]
    sub_df = sub_df.sort_values("Over-/Under-Reporting Index (%)", ascending=False)

    vals = sub_df["Over-/Under-Reporting Index (%)"]

    cmap = LinearSegmentedColormap.from_list(
        "custom_diverging",
        ["#d62728", "#ffffff", "#1f77b4"]
    )
    bar_colors = [to_hex(cmap(value)) for value in vals]

    fig, ax = plt.subplots(figsize=(5, 6.15)) 
    sns.barplot(
        data=sub_df,
        x="Over-/Under-Reporting Index (%)",
        y="Country",
        palette=bar_colors,
        ax=ax
    )

    ax.set_title("Over-/Under-Reporting Index by Subregions")
    ax.set_ylabel("")

    plt.tight_layout()
    return fig
