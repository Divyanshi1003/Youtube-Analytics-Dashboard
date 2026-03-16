import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import io
import tempfile

from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="YouTube Analytics Dashboard",
    layout="wide",
    page_icon="📊"
)


# ------------------------------------------------
# COLORFUL UI
# ------------------------------------------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(to right,#141e30,#243b55);
color:white;
}

h1,h2,h3{
color:#FFD700;
}

div[data-testid="metric-container"]{
background:linear-gradient(45deg,#ff512f,#dd2476);
padding:20px;
border-radius:12px;
color:white;
}

div[data-testid="metric-container"] label{
color:white !important;
font-size:18px;
}

div[data-testid="metric-container"] div{
color:white !important;
font-size:28px;
font-weight:bold;
}

</style>
""",unsafe_allow_html=True)


st.title("🚀 YouTube Channel Performance & Engagement Dashboard")


# ------------------------------------------------
# DATA GENERATION
# ------------------------------------------------

@st.cache_data
def load_data():

    np.random.seed(42)

    data={
        "video_id":[f"VID{i}" for i in range(1,401)],
        "title":[f"Video {i}" for i in range(1,401)],
        "views":np.random.randint(1000,500000,400),
        "likes":np.random.randint(100,20000,400),
        "comments":np.random.randint(10,5000,400),
        "publish_date":pd.date_range("2023-01-01",periods=400),
        "channel":np.random.choice(
            ["Tech Channel","Gaming Hub","Education Pro","Daily Vlogs","Music Beats","Fitness Guru"],
            400)
    }

    df=pd.DataFrame(data)

    df["engagement"]=(df["likes"]+df["comments"])/df["views"]*100

    df["month"]=df["publish_date"].dt.month
    df["year"]=df["publish_date"].dt.year
    df["day"]=df["publish_date"].dt.day

    return df


df=load_data()


# ------------------------------------------------
# PDF GENERATOR
# ------------------------------------------------

def generate_pdf(df):

    temp_file=tempfile.NamedTemporaryFile(delete=False,suffix=".pdf")

    pdf=SimpleDocTemplate(temp_file.name)

    styles=getSampleStyleSheet()

    elements=[]

    title=Paragraph("YouTube Analytics Report",styles["Title"])

    elements.append(title)

    data=[df.columns.tolist()] + df.head(20).values.tolist()

    table=Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.grey),
        ("TEXTCOLOR",(0,0),(-1,0),colors.whitesmoke),
        ("GRID",(0,0),(-1,-1),1,colors.black)
    ]))

    elements.append(table)

    pdf.build(elements)

    return temp_file.name


# ------------------------------------------------
# SIDEBAR MENU
# ------------------------------------------------

st.sidebar.title("📂 Navigation")

menu=st.sidebar.radio(
"Select Page",
[
"Dashboard",
"Video Analytics",
"Channel Comparison",
"Search & Filters",
"Advanced Analytics",
"Audience Heatmap",
"AI Insights",
"Report Export"
]
)


# ------------------------------------------------
# DASHBOARD
# ------------------------------------------------

if menu=="Dashboard":

    st.header("📊 Dashboard Overview")

    c1,c2,c3,c4=st.columns(4)

    c1.metric("Total Videos",len(df))
    c2.metric("Total Views",int(df.views.sum()))
    c3.metric("Total Likes",int(df.likes.sum()))
    c4.metric("Total Comments",int(df.comments.sum()))

    st.divider()

    col1,col2=st.columns(2)

    monthly=df.groupby("month")["views"].sum().reset_index()

    fig1=px.line(monthly,x="month",y="views",markers=True)

    col1.plotly_chart(fig1,use_container_width=True)

    channel=df.groupby("channel")["views"].sum().reset_index()

    fig2=px.bar(channel,x="channel",y="views",color="channel")

    col2.plotly_chart(fig2,use_container_width=True)

    col3,col4=st.columns(2)

    fig3=px.scatter(df,x="views",y="likes",color="channel")

    col3.plotly_chart(fig3,use_container_width=True)

    yearly=df.groupby("year")["views"].sum().reset_index()

    fig4=px.area(yearly,x="year",y="views")

    col4.plotly_chart(fig4,use_container_width=True)

    col5,col6=st.columns(2)

    like_chart=df.groupby("channel")["likes"].sum().reset_index()

    fig5=px.pie(like_chart,names="channel",values="likes")

    col5.plotly_chart(fig5,use_container_width=True)

    comment_chart=df.groupby("channel")["comments"].sum().reset_index()

    fig6=px.bar(comment_chart,x="channel",y="comments",color="channel")

    col6.plotly_chart(fig6,use_container_width=True)


# ------------------------------------------------
# VIDEO ANALYTICS
# ------------------------------------------------

elif menu=="Video Analytics":

    st.header("🏆 Top 10 Videos Leaderboard")

    top=df.sort_values("views",ascending=False).head(10)

    st.dataframe(top)

    fig=px.bar(top,x="title",y="views",color="views")

    st.plotly_chart(fig,use_container_width=True)


# ------------------------------------------------
# CHANNEL COMPARISON
# ------------------------------------------------

elif menu=="Channel Comparison":

    st.header("📊 Channel Comparison")

    selected=st.multiselect(
        "Select Channels",
        df.channel.unique(),
        default=df.channel.unique()
    )

    data=df[df.channel.isin(selected)]

    chart=data.groupby("channel")["views"].sum().reset_index()

    fig=px.bar(chart,x="channel",y="views",color="channel")

    st.plotly_chart(fig,use_container_width=True)


# ------------------------------------------------
# SEARCH FILTERS
# ------------------------------------------------

elif menu=="Search & Filters":

    st.header("🔍 Search & Filter Videos")

    video=st.text_input("Video ID")

    channel=st.multiselect("Channel",df.channel.unique())

    views=st.slider(
        "Views Range",
        int(df.views.min()),
        int(df.views.max()),
        (1000,200000)
    )

    filtered=df.copy()

    if video:
        filtered=filtered[
            filtered.video_id.str.contains(video)
        ]

    if channel:
        filtered=filtered[
            filtered.channel.isin(channel)
        ]

    filtered=filtered[
        (filtered.views>=views[0]) &
        (filtered.views<=views[1])
    ]

    st.dataframe(filtered)


# ------------------------------------------------
# ADVANCED ANALYTICS
# ------------------------------------------------

elif menu=="Advanced Analytics":

    tab1,tab2,tab3=st.tabs(["Monthly","Yearly","Daily"])

    with tab1:

        monthly=df.groupby("month")["views"].sum().reset_index()

        fig=px.line(monthly,x="month",y="views")

        st.plotly_chart(fig,use_container_width=True)

    with tab2:

        yearly=df.groupby("year")["views"].sum().reset_index()

        fig=px.bar(yearly,x="year",y="views")

        st.plotly_chart(fig,use_container_width=True)

    with tab3:

        daily=df.groupby("day")["views"].sum().reset_index()

        fig=px.area(daily,x="day",y="views")

        st.plotly_chart(fig,use_container_width=True)


# ------------------------------------------------
# HEATMAP
# ------------------------------------------------

elif menu=="Audience Heatmap":

    st.header("🔥 Audience Engagement Heatmap")

    heat=df.groupby(["month","day"])["views"].sum().reset_index()

    fig=px.density_heatmap(
        heat,
        x="day",
        y="month",
        z="views",
        color_continuous_scale="rainbow"
    )

    st.plotly_chart(fig,use_container_width=True)


# ------------------------------------------------
# AI INSIGHTS
# ------------------------------------------------

elif menu=="AI Insights":

    st.header("🤖 AI Insights")

    avg=df.engagement.mean()

    if avg>10:
        st.success("High Engagement Channel")
    elif avg>5:
        st.warning("Moderate Engagement")
    else:
        st.error("Low Engagement")

    top=df.sort_values("views",ascending=False).head(5)

    st.subheader("Top Performing Videos")

    st.dataframe(top[["title","views","likes","comments"]])


# ------------------------------------------------
# REPORT EXPORT
# ------------------------------------------------

elif menu=="Report Export":

    st.header("📁 Download Reports")

    st.download_button(
        "Download CSV",
        df.to_csv(index=False),
        "youtube_data.csv"
    )

    buffer=io.BytesIO()

    with pd.ExcelWriter(buffer,engine="openpyxl") as writer:
        df.to_excel(writer,index=False)

    st.download_button(
        "Download Excel",
        buffer.getvalue(),
        "youtube_data.xlsx"
    )

    pdf_file=generate_pdf(df)

    with open(pdf_file,"rb") as f:

        st.download_button(
            "Download PDF Report",
            f,
            "youtube_report.pdf"
        )