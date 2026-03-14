import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="OLA Ride Analytics", layout="wide")

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

/* App Background */
.stApp{
background-image:url("https://images.unsplash.com/photo-1518779578993-ec3579fee39f");
background-size:cover;
background-attachment:fixed;
}

/* Sidebar */
[data-testid="stSidebar"]{
background-image:url("https://images.unsplash.com/photo-1502877338535-766e1452684a");
background-size:cover;
}

[data-testid="stSidebar"] *{
color:white !important;
}

/* Headings */
h1,h2,h3{
color:white !important;
}

/* Glassmorphism Cards */
.kpi{
background:rgba(255,255,255,0.1);
backdrop-filter:blur(10px);
padding:20px;
border-radius:15px;
text-align:center;
box-shadow:0 0 15px rgba(0,255,255,0.4);
}

.kpi h3{
color:#e5e7eb;
}

.kpi h2{
color:#22c55e;
}

/* Footer */
.footer{
text-align:center;
padding:20px;
font-size:18px;
color:black;
font-weight:bold;
}

</style>
""",unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/ola_rides_cleaned.csv")
    return df

df = load_data()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.image(
"https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/Ola_Cabs_logo.svg/512px-Ola_Cabs_logo.svg.png",
width=150
)

st.sidebar.title("Navigation")
page = st.sidebar.radio("",["Operational Dashboard","SQL Dashboard"])

# =====================================================
# OPERATIONAL DASHBOARD
# =====================================================

if page=="Operational Dashboard":

    st.title("🚖 OLA Operational Dashboard")

    success=df[df["Booking_Status"]=="Success"]

    revenue=success["Booking_Value"].sum()
    success_rate=(len(success)/len(df))*100
    avg_distance=df["Ride_Distance"].mean()
    total_rides=len(df)

    col1,col2,col3,col4=st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="kpi">
        <h3>Total Revenue</h3>
        <h2>₹{revenue/1000000:.1f}M</h2>
        </div>
        """,unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi">
        <h3>Success Rate</h3>
        <h2>{success_rate:.2f}%</h2>
        </div>
        """,unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi">
        <h3>Average Distance</h3>
        <h2>{avg_distance:.2f} km</h2>
        </div>
        """,unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="kpi">
        <h3>Total Rides</h3>
        <h2>{total_rides}</h2>
        </div>
        """,unsafe_allow_html=True)

    st.markdown(" ")

    col1,col2=st.columns(2)

    rev_vehicle=success.groupby("Vehicle_Type")["Booking_Value"].sum().reset_index()

    fig1=px.bar(
        rev_vehicle,
        x="Vehicle_Type",
        y="Booking_Value",
        color="Vehicle_Type",
        title="Revenue by Vehicle Type"
    )

    fig1.update_layout(template="plotly_dark")

    col1.plotly_chart(fig1,use_container_width=True)

    status=df["Booking_Status"].value_counts().reset_index()
    status.columns=["Status","Count"]

    fig2=px.pie(
        status,
        names="Status",
        values="Count",
        title="Booking Status Distribution"
    )

    fig2.update_layout(template="plotly_dark")

    col2.plotly_chart(fig2,use_container_width=True)

    col3,col4=st.columns(2)

    payment=df["Payment_Method"].value_counts().reset_index()
    payment.columns=["Method","Count"]

    fig3=px.bar(
        payment,
        x="Method",
        y="Count",
        color="Method",
        title="Payment Method Usage"
    )

    fig3.update_layout(template="plotly_dark")

    col3.plotly_chart(fig3,use_container_width=True)

    rating=df.groupby("Vehicle_Type")["Driver_Ratings"].mean().reset_index()

    fig4=px.bar(
        rating,
        x="Vehicle_Type",
        y="Driver_Ratings",
        color="Vehicle_Type",
        title="Average Driver Ratings by Vehicle"
    )

    fig4.update_layout(template="plotly_dark")

    col4.plotly_chart(fig4,use_container_width=True)

# =====================================================
# SQL DASHBOARD (10 QUERIES)
# =====================================================

if page=="SQL Dashboard":

    st.title("📊 SQL Insights Dashboard")

    col1,col2=st.columns(2)

    # 1 Successful bookings by vehicle
    success=df[df["Booking_Status"]=="Success"]
    fig1=px.histogram(success,x="Vehicle_Type",color="Vehicle_Type",
    title="Successful Bookings by Vehicle Type")
    fig1.update_layout(template="plotly_dark")
    col1.plotly_chart(fig1,use_container_width=True)

    # 2 Average ride distance
    avg_dist=df.groupby("Vehicle_Type")["Ride_Distance"].mean().reset_index()
    fig2=px.bar(avg_dist,x="Vehicle_Type",y="Ride_Distance",color="Vehicle_Type",
    title="Average Ride Distance per Vehicle")
    fig2.update_layout(template="plotly_dark")
    col2.plotly_chart(fig2,use_container_width=True)

    col3,col4=st.columns(2)

    # 3 Customer cancelled rides
    cust_cancel=df["Canceled_Rides_by_Customer"].value_counts().reset_index()
    cust_cancel.columns=["Reason","Count"]
    fig3=px.pie(cust_cancel,names="Reason",values="Count",
    title="Customer Cancellation Reasons")
    fig3.update_layout(template="plotly_dark")
    col3.plotly_chart(fig3,use_container_width=True)

    # 4 Top 5 customers
    top=df.groupby("Customer_ID").size().reset_index(name="Rides").sort_values("Rides",ascending=False).head(5)
    fig4=px.bar(top,x="Customer_ID",y="Rides",color="Customer_ID",
    title="Top 5 Customers by Rides")
    fig4.update_layout(template="plotly_dark")
    col4.plotly_chart(fig4,use_container_width=True)

    col5,col6=st.columns(2)

    # 5 Driver cancelled rides
    driver=df["Canceled_Rides_by_Driver"].value_counts().reset_index()
    driver.columns=["Reason","Count"]
    fig5=px.pie(driver,names="Reason",values="Count",
    title="Driver Cancellation Reasons")
    fig5.update_layout(template="plotly_dark")
    col5.plotly_chart(fig5,use_container_width=True)

    # 6 Prime Sedan driver ratings
    prime=df[df["Vehicle_Type"]=="Prime Sedan"]
    fig6=px.box(prime,y="Driver_Ratings",
    title="Driver Ratings Distribution (Prime Sedan)")
    fig6.update_layout(template="plotly_dark")
    col6.plotly_chart(fig6,use_container_width=True)

    col7,col8=st.columns(2)

    # 7 UPI rides
    upi=df[df["Payment_Method"]=="UPI"]
    fig7=px.histogram(upi,x="Vehicle_Type",color="Vehicle_Type",
    title="UPI Payments by Vehicle Type")
    fig7.update_layout(template="plotly_dark")
    col7.plotly_chart(fig7,use_container_width=True)

    # 8 Average customer rating
    cust_rate=df.groupby("Vehicle_Type")["Customer_Rating"].mean().reset_index()
    fig8=px.bar(cust_rate,x="Vehicle_Type",y="Customer_Rating",color="Vehicle_Type",
    title="Average Customer Rating by Vehicle")
    fig8.update_layout(template="plotly_dark")
    col8.plotly_chart(fig8,use_container_width=True)

    col9,col10=st.columns(2)

    # 9 Total booking value
    total_booking=df[df["Booking_Status"]=="Success"]["Booking_Value"].sum()
    value_df=pd.DataFrame({"Metric":["Total Booking Value"],"Value":[total_booking]})
    fig9=px.bar(value_df,x="Metric",y="Value",
    title="Total Booking Value")
    fig9.update_layout(template="plotly_dark")
    col9.plotly_chart(fig9,use_container_width=True)

    # 10 Incomplete rides reason
    incomplete=df["Incomplete_Rides_Reason"].value_counts().reset_index()
    incomplete.columns=["Reason","Count"]
    fig10=px.bar(incomplete,x="Reason",y="Count",color="Reason",
    title="Incomplete Ride Reasons")
    fig10.update_layout(template="plotly_dark")
    col10.plotly_chart(fig10,use_container_width=True)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown(
"""
<div class="footer">
BUILT WITH ❤️ BY SARTHAK MISHRA
</div>
""",
unsafe_allow_html=True
)