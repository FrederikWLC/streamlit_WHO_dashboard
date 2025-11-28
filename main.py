import streamlit as st
import pandas as pd

from plots import (
    death_rate_figure,
    death_block_barplot_figure,
    death_subregion_barplot_figure,
    subregions_figure,
    excess_death_rate_figure,
    excess_death_block_barplot_figure,
    excess_death_subregion_barplot_figure
)

from data.europe import (
    get_europe_data_WHO,
    get_europe_data_OWID,
    get_merged_europe_data,
    EUROPE_REGIONS,
    COUNTRY_NAMES,
    EUROPE_REGION_COLORS
)

from icons import flag_svg


st.set_page_config(
    page_title="European COVID Dashboard",
    layout="wide"
)

st.markdown("""
    <style>
            
    /* remove vertical padding BETWEEN streamlit columns */
    div[data-testid="column"] > div:nth-child(1) {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }

    /* remove bottom padding inside those column containers */
    div[data-testid="column"] > div {
        margin-bottom: 0 !important;
        padding-bottom: 0 !important;
    }
            

    h1 {
        margin-top: 0px !important;
        padding-top: 0px !important;
    }

    div.block-container {
        padding-top: 20px !important;
        margin-top: 0 !important;
    }  

    /* Remove Streamlit default header */
    header {visibility: hidden;}
    header {height: 0px;}  

    /* prevent Streamlit from generating <div class='arrow-bar'></div> */
    .arrow-bar-btnrow { 
        display: flex;
        gap: 0px;
        margin-top: 0px;
        margin-bottom: 16px;
        height: 46px;
    }

    .stButton > button {
        width: 100%;
        height: 46px !important;
        border: none !important;
        font-weight: 600;
        color: #1d1d1d !important;
        background: #e8ecf3 !important;
        cursor: pointer;
        padding-left: 28px;
        padding-right: 45px;
        clip-path: polygon(0% 0%, 85% 0%, 100% 50%, 85% 100%, 0% 100%);
        transition: background 0.12s ease;
    }

    .stButton > button:disabled {
        background: #1f77d0 !important;
        color: white !important;
        cursor: default !important;
        box-shadow: 0 0 0 2px #1059a3 inset !important;
    }

    .stButton > button:hover:enabled {
        background: #d4d9e3 !important;
    }

    .stButton > button:active {
        cursor: progress !important;
    }
    </style>
""", unsafe_allow_html=True)

# CACHING
@st.cache_data
def load_raw():
    df_WHO = pd.read_csv("WHO-COVID-19-global-daily-data-clean.csv")
    df_OWID = pd.read_csv(
        "https://catalog.ourworldindata.org/garden/excess_mortality/latest/excess_mortality/excess_mortality.csv"
    )
    return df_WHO, df_OWID

@st.cache_data
def prep_WHO(df):
    return get_europe_data_WHO(df)

@st.cache_data
def prep_OWID(df):
    return get_europe_data_OWID(df)

@st.cache_data
def prep_merged(df_WHO, df_OWID):
    return get_merged_europe_data(df_WHO, df_OWID)


df_WHO, df_OWID = load_raw()
df_WHO_europe = prep_WHO(df_WHO)
df_OWID_europe = prep_OWID(df_OWID)
df_merged_europe = prep_merged(df_WHO, df_OWID)

if "page" not in st.session_state:
    st.session_state.page = "page1"

# Start of displays
html_header = """
<div style='display:flex; align-items:center; gap:14px; margin-bottom:10px; margin-top:-5px;'>
    <img src='https://upload.wikimedia.org/wikipedia/commons/2/26/World_Health_Organization_Logo.svg' style='height:40px; width:auto;'>
    <div style='font-size:22px; font-weight:600; line-height:1.1;'>
        East/West Divide in European COVID-19 Management<br>
        <span style='font-size:16px; font-weight:400; color:gray;'>An analysis of lethality and excess deaths using WHO and OWID data</span>
    </div>
</div>
"""

st.markdown(html_header, unsafe_allow_html=True)

pages = {
    "page1": "What? - Lethality higher in the East",
    "page2": "Really? - Underreporting in the East",
    "page3": "So what? - Let's improve infrastructure"
}


arrow_container = st.container()

with arrow_container:

    st.markdown("<div class='arrow-bar'>", unsafe_allow_html=True)

    cols = st.columns(len(pages))

    for i, (key, label) in enumerate(pages.items()):
        is_selected = (st.session_state.page == key)

        with cols[i]:
            if st.button(label, key=f"btn_{key}", disabled=is_selected, use_container_width=True):
                st.session_state.page = key
                st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


page_container = st.container()


# PAGE 1 — WHAT?  (Lethality)
with page_container:
    if st.session_state.page == "page1":


        st.title("While Western Europe had more absolute cases, Eastern Europe and the Balkans showed higher lethality")


        col_block, col_map, col_sub,  = st.columns([1, 1.28, 1])

        with col_block:
            st.pyplot(death_block_barplot_figure(df_WHO_europe))

        with col_map:
            st.plotly_chart(
                death_rate_figure(df_WHO_europe),
                use_container_width=True,
                config={"displayModeBar": False}
            )

        with col_sub:
            st.pyplot(death_subregion_barplot_figure(df_WHO_europe))


        with st.expander("See region definitions", expanded=False):

            st.subheader("European Subregions")

            left_defs, right_map = st.columns([2, 1])

            with left_defs:
                for region, codes in EUROPE_REGIONS.items():
                    flags = "".join(flag_svg(c, COUNTRY_NAMES[c], size=20) for c in codes)
                    dot = EUROPE_REGION_COLORS[region] + "CC"
                    st.markdown(
                        f"""
                        <div style='margin-bottom:6px;'>
                            <b style='color:{dot};'>●</b> 
                            <b>{region}:</b> {flags}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            with right_map:
                region_map_df = pd.DataFrame(
                    [(COUNTRY_NAMES[c], r)
                        for r, codes in EUROPE_REGIONS.items()
                        for c in codes],
                    columns=["Country", "Region"]
                )

                st.plotly_chart(
                    subregions_figure(region_map_df, EUROPE_REGION_COLORS),
                    use_container_width=True,
                    config={"displayModeBar": False}
                )
    
# PAGE 2 — REALLY? (Underreporting)
    elif st.session_state.page == "page2":

        st.title("Non-COVID Classified Excess Deaths Reveal Underreporting in Eastern Europe and the Balkans")


        col_block, col_map, col_sub = st.columns([1, 1.28, 1])

        with col_block:
            st.pyplot(excess_death_block_barplot_figure(df_merged_europe))

        with col_map:
            st.plotly_chart(
                excess_death_rate_figure(df_merged_europe),
                use_container_width=True,
                config={"displayModeBar": False}
            )

        with col_sub:
            st.pyplot(excess_death_subregion_barplot_figure(df_merged_europe))


# PAGE 3 — SO WHAT?
    elif st.session_state.page == "page3":
        col1, col2 = st.columns([1,1])
        with col1:
            st.image("https://cdn.who.int/media/images/default-source/our-work/who-068118-square.jpg?sfvrsn=4ce72452_13")
        with col2:
            st.title("Strengthening Eastern European & Balkan Health Systems")
            st.markdown("""
                <div style='font-size:22px; line-height:1.55;'>
                Western European consultants could play a decisive role in helping Eastern Europe and the Balkans- especially EU member states - upgrade their public-health infrastructure. By supporting hospitals, ministries, and local agencies directly, they can help standardize reporting practices, modernize digital surveillance systems, and improve hospital preparedness to prevent overflow. The goal isn’t to replace local expertise but to strengthen it through targeted knowledge transfer, ensuring faster detection, clearer reporting, and fewer preventable deaths in future health emergencies.
                </div>
            """, unsafe_allow_html=True)