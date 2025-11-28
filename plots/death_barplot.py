import seaborn as sns
import matplotlib.pyplot as plt
from data.europe import EUROPE_REGIONS, EUROPE_BLOCKS

def death_block_barplot_figure(df):

    blocks_df = df[df["Country"].isin(EUROPE_BLOCKS.keys())][["Country", "Death Rate (%)"]]
    blocks_df = blocks_df.sort_values("Death Rate (%)", ascending=True)

    plt.figure(figsize=(5, 6))
    sns.barplot(
        data=blocks_df,
        x="Country",
        y="Death Rate (%)",
        palette="Reds"
    )

    plt.title("Death Rate by East/West Divide")
    plt.xlabel("")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    return plt.gcf()

def death_subregion_barplot_figure(df):

    subregions_df = df[df["Country"].isin(EUROPE_REGIONS.keys())][["Country", "Death Rate (%)"]]
    subregions_df = subregions_df.sort_values("Death Rate (%)", ascending=True)

    plt.figure(figsize=(5, 6))
    sns.barplot(
        data=subregions_df,
        x="Death Rate (%)",
        y="Country",
        palette="Reds"
    )

    plt.title("Death Rate by European Subregions")
    plt.ylabel("")
    plt.tight_layout()

    return plt.gcf()
