import streamlit as st
import pandas as pd
import plotly.express as px
import json
import urllib.request

@st.cache_data
def load_thailand_geojson():

    url = (
        "https://raw.githubusercontent.com/apisit/"
        "thailand.json/master/thailand.json"
    )

    with urllib.request.urlopen(url) as response:

        return json.load(response)

province_map = {

    "กาฬสินธุ์": "Kalasin",
    "ร้อยเอ็ด": "Roi Et",
    "สกลนคร": "Sakon Nakhon",
    "อุดรธานี": "Udon Thani",
    "ขอนแก่น": "Khon Kaen",
    "สระบุรี": "Saraburi",
    "อำนาจเจริญ": "Amnat Charoen",
    "อุบลราชธานี": "Ubon Ratchathani",
    "มหาสารคาม": "Maha Sarakham",
    "มุกดาหาร": "Mukdahan",
    "นครราชสีมา": "Nakhon Ratchasima",
    "ปทุมธานี": "Pathum Thani",
    "สุรินทร์": "Surin",
    "ยโสธร": "Yasothon",
    "บุรีรัมย์": "Buriram",
    "กรุงเทพมหานคร": "Bangkok",
    "เพชรบูรณ์": "Phetchabun",
    "สระแก้ว": "Sa Kaeo",
    "ชลบุรี": "Chonburi",
    "หนองคาย": "Nong Khai"
}

def show_dashboard_geo(
    df,
    theme_color
):

    left_col, right_col = st.columns(
        [1, 1]
    )

    with left_col:
        
        st.markdown(
            "## 🏆 Top จังหวัดโรงเรียน"
        )
        
        
        
        
        if "จังหวัดโรงเรียน" in df.columns:
            
            
            df["จังหวัดโรงเรียน"] = (
                
                df["จังหวัดโรงเรียน"]
                

                .replace({

                    "การฬสินธุ์": "กาฬสินธุ์",
                    "บุรีรีมย์": "บุรีรัมย์",
                    "เพรชบูรณ์": "เพชรบูรณ์"
                })
            )
            
            province_count = (

                df["จังหวัดโรงเรียน"]

                .dropna()

                .value_counts()

                .reset_index()
            )
            
            province_count.columns = [

                "จังหวัด",

                "จำนวนผู้สมัคร"
            ]
            
            province_count["province_en"] = (

                province_count["จังหวัด"]

                .replace(
                    province_map
                )
            )
            
            
            geojson_data = load_thailand_geojson()
            
            
            province_names = []
            
            for feature in geojson_data["features"]:
                
                province_names.append(
                    feature["properties"]["name"]
                )
        
            
            fig = px.choropleth(
                
                province_count,
                
                geojson=geojson_data,
                
                featureidkey="properties.name",
                
                 locations="province_en",

                color="จำนวนผู้สมัคร",

                color_continuous_scale="Blues"
            
            )
            
            fig.update_geos(
                

                fitbounds="locations",

                visible=False
            )
            
            
            fig.update_layout(
                
                height=500,
                
                margin=dict(
                    
                    l=0,
                    r=0,
                    t=0,
                    b=0
                )
            )
            
            st.plotly_chart(
                
                fig,
                
                width="stretch"
            )

        else:
            
            st.warning(
                "ไม่ำบ Colum จังหวัดโรงเรียน"
            )

    with right_col:

        st.markdown(
            "## 📈 แนวโน้มผู้สมัคร"
        )

        if "วันที่สมัคร" in df.columns:

            trend_df = df.copy()

            trend_df["วันที่สมัคร"] = pd.to_datetime(
                

                trend_df["วันที่สมัคร"],

                errors="coerce"
            )

            trend_count = (

                trend_df

                .groupby(

                    trend_df["วันที่สมัคร"].dt.date

                )

                .size()

                .reset_index(
                    name="จำนวนผู้สมัคร"
                )
            )

            fig = px.line(

                trend_count,

                x="วันที่สมัคร",

                y="จำนวนผู้สมัคร",

                markers=True
            )

            fig.update_layout(

                height=500,

                xaxis_title="วันที่",

                yaxis_title="จำนวนผู้สมัคร",

                margin=dict(

                    l=20,
                    r=20,
                    t=20,
                    b=20
                )
            )

            st.plotly_chart(

                fig,

                width="stretch"
            )

        else:

            st.warning(
                "ไม่พบ Column วันที่สมัคร"
            )