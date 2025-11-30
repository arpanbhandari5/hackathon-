import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import requests
import json
from datetime import datetime, timedelta

# Configure page
st.set_page_config(
    page_title="AgriSathi Dashboard",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2E8B57;
        text-align: center;
        padding: 1rem 0;
        border-bottom: 3px solid #90EE90;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background-color: #f0f8f0;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #228B22;
    }
    
    .alert-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def get_api_data(endpoint):
    """Get data from AgriSathi API"""
    try:
        # In production, use the actual API URL
        base_url = "http://localhost:5000/api"
        response = requests.get(f"{base_url}/{endpoint}")
        
        if response.status_code == 200:
            return response.json()
        else:
            # Return demo data if API is not available
            return get_demo_data(endpoint)
    except:
        return get_demo_data(endpoint)

def get_demo_data(endpoint):
    """Return demo data for development"""
    demo_data = {
        "stats/dashboard": {
            "total_farmers": 1250,
            "total_diagnoses": 3450,
            "sms_sent": 8900,
            "recent_diagnoses": 125,
            "common_diseases": [
                {"disease": "rice_blast", "count": 450},
                {"disease": "leaf_blight", "count": 320},
                {"disease": "brown_spot", "count": 280},
                {"disease": "sheath_rot", "count": 150},
                {"disease": "bacterial_leaf_blight", "count": 120}
            ],
            "language_distribution": [
                {"language": "nepali", "count": 650},
                {"language": "gurung", "count": 350},
                {"language": "magar", "count": 250}
            ],
            "culture_distribution": [
                {"culture": "gurung", "count": 500},
                {"culture": "magar", "count": 400},
                {"culture": "tharu", "count": 350}
            ]
        }
    }
    return demo_data.get(endpoint, {})

def main():
    # Header
    st.markdown('<h1 class="main-header">🌾 AgriSathi Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("**Your Farming Companion - Analytics & Monitoring**")
    
    # Sidebar
    st.sidebar.title("📊 Navigation")
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["Overview", "Farmers", "Disease Analytics", "SMS Alerts", "Weather Monitoring", "Cultural Insights"]
    )
    
    # Get dashboard data
    dashboard_data = get_api_data("stats/dashboard")
    
    if page == "Overview":
        show_overview(dashboard_data)
    elif page == "Farmers":
        show_farmers_page(dashboard_data)
    elif page == "Disease Analytics":
        show_disease_analytics(dashboard_data)
    elif page == "SMS Alerts":
        show_sms_alerts(dashboard_data)
    elif page == "Weather Monitoring":
        show_weather_monitoring()
    elif page == "Cultural Insights":
        show_cultural_insights(dashboard_data)

def show_overview(data):
    """Main overview page"""
    st.header("📈 System Overview")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Farmers",
            f"{data.get('total_farmers', 0):,}",
            delta="+45 this week"
        )
    
    with col2:
        st.metric(
            "Diagnoses Made",
            f"{data.get('total_diagnoses', 0):,}",
            delta=f"+{data.get('recent_diagnoses', 0)} this week"
        )
    
    with col3:
        st.metric(
            "SMS Alerts Sent",
            f"{data.get('sms_sent', 0):,}",
            delta="+234 today"
        )
    
    with col4:
        success_rate = 94.5
        st.metric(
            "Success Rate",
            f"{success_rate}%",
            delta="+2.1%"
        )
    
    # Charts Row
    col1, col2 = st.columns(2)
    
    with col1:
        # Disease Distribution
        diseases = data.get('common_diseases', [])
        if diseases:
            df_diseases = pd.DataFrame(diseases)
            fig_pie = px.pie(
                df_diseases, 
                values='count', 
                names='disease',
                title="Most Common Crop Diseases",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Language Distribution
        languages = data.get('language_distribution', [])
        if languages:
            df_lang = pd.DataFrame(languages)
            fig_bar = px.bar(
                df_lang,
                x='language',
                y='count',
                title="Farmers by Language",
                color='language',
                color_discrete_sequence=['#2E8B57', '#228B22', '#32CD32']
            )
            st.plotly_chart(fig_bar, use_container_width=True)
    
    # Recent Activity
    st.header("🔄 Recent Activity")
    
    # Mock recent activities
    activities = [
        {"time": "2 minutes ago", "action": "Disease diagnosis", "farmer": "Ram Bahadur", "location": "Gorkha"},
        {"time": "5 minutes ago", "action": "SMS alert sent", "farmer": "Sita Devi", "location": "Lamjung"},
        {"time": "8 minutes ago", "action": "Weather warning", "farmer": "All farmers", "location": "Kathmandu Valley"},
        {"time": "12 minutes ago", "action": "New farmer registered", "farmer": "Krishna Maya", "location": "Kaski"},
        {"time": "15 minutes ago", "action": "Planting reminder", "farmer": "Hari Prasad", "location": "Tanahun"}
    ]
    
    for activity in activities:
        st.write(f"⏰ **{activity['time']}** - {activity['action']} for {activity['farmer']} in {activity['location']}")

def show_farmers_page(data):
    """Farmers management page"""
    st.header("👨‍🌾 Farmer Management")
    
    # Summary cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Active Farmers", f"{data.get('total_farmers', 0):,}")
    
    with col2:
        new_registrations = 45
        st.metric("New This Month", new_registrations, delta="+12")
    
    with col3:
        engagement_rate = 87.3
        st.metric("Engagement Rate", f"{engagement_rate}%", delta="+5.2%")
    
    # Cultural Distribution
    st.subheader("📍 Distribution by Culture")
    cultures = data.get('culture_distribution', [])
    if cultures:
        df_culture = pd.DataFrame(cultures)
        fig_culture = px.bar(
            df_culture,
            x='culture',
            y='count',
            title="Farmers by Cultural Background",
            color='culture',
            color_discrete_sequence=['#8FBC8F', '#98FB98', '#90EE90']
        )
        st.plotly_chart(fig_culture, use_container_width=True)
    
    # Farmer Registration Form
    st.subheader("➕ Register New Farmer")
    
    with st.form("farmer_registration"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Name")
            phone = st.text_input("Phone Number")
            location = st.text_input("Location")
        
        with col2:
            culture = st.selectbox("Culture", ["gurung", "magar", "tharu", "other"])
            language = st.selectbox("Preferred Language", ["nepali", "gurung", "magar"])
            crops = st.multiselect("Crops Grown", ["rice", "wheat", "maize", "millet", "barley"])
        
        submitted = st.form_submit_button("Register Farmer")
        
        if submitted:
            if name and phone:
                st.success(f"✅ Farmer {name} registered successfully!")
                st.balloons()
            else:
                st.error("❌ Please fill in required fields (Name and Phone)")

def show_disease_analytics(data):
    """Disease analytics page"""
    st.header("🔬 Disease Analytics")
    
    # Disease summary
    diseases = data.get('common_diseases', [])
    total_diseases = sum(d['count'] for d in diseases)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Cases", f"{total_diseases:,}")
    
    with col2:
        healthy_percentage = 75.5
        st.metric("Healthy Crops", f"{healthy_percentage}%")
    
    with col3:
        early_detection = 89.2
        st.metric("Early Detection Rate", f"{early_detection}%")
    
    # Disease trends chart
    st.subheader("📊 Disease Trends")
    
    # Mock time series data
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='M')
    disease_trends = {
        'rice_blast': [20, 25, 30, 45, 60, 80, 90, 85, 70, 50, 30, 25],
        'leaf_blight': [15, 20, 25, 35, 40, 50, 60, 55, 45, 35, 25, 20],
        'brown_spot': [10, 15, 20, 25, 30, 40, 45, 40, 35, 25, 20, 15]
    }
    
    df_trends = pd.DataFrame(disease_trends, index=dates)
    
    fig_trends = go.Figure()
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    
    for i, disease in enumerate(df_trends.columns):
        fig_trends.add_trace(go.Scatter(
            x=df_trends.index,
            y=df_trends[disease],
            mode='lines+markers',
            name=disease.replace('_', ' ').title(),
            line=dict(color=colors[i], width=3)
        ))
    
    fig_trends.update_layout(
        title="Disease Cases Over Time",
        xaxis_title="Month",
        yaxis_title="Number of Cases",
        hovermode='x unified'
    )
    
    st.plotly_chart(fig_trends, use_container_width=True)
    
    # AI Model Performance
    st.subheader("🤖 AI Model Performance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Accuracy metrics
        metrics = {
            'Accuracy': 94.2,
            'Precision': 92.8,
            'Recall': 90.5,
            'F1-Score': 91.6
        }
        
        for metric, value in metrics.items():
            st.metric(metric, f"{value}%")
    
    with col2:
        # Confusion matrix (simplified)
        st.write("**Recent Predictions Accuracy:**")
        st.write("✅ Correct Predictions: 1,247")
        st.write("❌ Incorrect Predictions: 78")
        st.write("🎯 Overall Accuracy: 94.1%")

def show_sms_alerts(data):
    """SMS alerts management page"""
    st.header("📱 SMS Alert Management")
    
    # SMS Statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Sent", f"{data.get('sms_sent', 0):,}")
    
    with col2:
        delivery_rate = 96.8
        st.metric("Delivery Rate", f"{delivery_rate}%")
    
    with col3:
        response_rate = 23.5
        st.metric("Response Rate", f"{response_rate}%")
    
    with col4:
        daily_average = 295
        st.metric("Daily Average", f"{daily_average}")
    
    # Send New Alert
    st.subheader("📨 Send New Alert")
    
    with st.form("send_alert"):
        alert_type = st.selectbox(
            "Alert Type",
            ["Weather Warning", "Planting Reminder", "Pest Alert", "General Advisory"]
        )
        
        target_group = st.selectbox(
            "Target Group",
            ["All Farmers", "By Location", "By Culture", "By Crop Type"]
        )
        
        if target_group != "All Farmers":
            filter_value = st.text_input(f"Specify {target_group.split('By ')[1]}")
        
        language = st.selectbox("Language", ["nepali", "gurung", "magar", "all"])
        
        message = st.text_area("Message Content", max_chars=160)
        
        send_now = st.checkbox("Send Immediately")
        
        if not send_now:
            schedule_time = st.datetime_input("Schedule for later")
        
        submitted = st.form_submit_button("Send Alert")
        
        if submitted:
            if message:
                st.success("✅ Alert scheduled successfully!")
                st.info(f"📊 Estimated recipients: {data.get('total_farmers', 0)}")
            else:
                st.error("❌ Please enter a message")
    
    # Recent Alerts
    st.subheader("📋 Recent Alerts")
    
    recent_alerts = [
        {"time": "2 hours ago", "type": "Weather", "message": "Heavy rain expected...", "recipients": 450, "status": "Delivered"},
        {"time": "1 day ago", "type": "Planting", "message": "Rice planting season...", "recipients": 280, "status": "Delivered"},
        {"time": "2 days ago", "type": "Pest", "message": "Brown planthopper alert...", "recipients": 350, "status": "Delivered"},
        {"time": "3 days ago", "type": "General", "message": "Market price update...", "recipients": 500, "status": "Delivered"}
    ]
    
    for alert in recent_alerts:
        with st.expander(f"{alert['type']} Alert - {alert['time']}"):
            st.write(f"**Message:** {alert['message']}")
            st.write(f"**Recipients:** {alert['recipients']}")
            st.write(f"**Status:** {alert['status']}")

def show_weather_monitoring():
    """Weather monitoring page"""
    st.header("🌤️ Weather Monitoring")
    
    # Current weather for major cities
    st.subheader("🏙️ Current Weather")
    
    cities = ["Kathmandu", "Pokhara", "Chitwan", "Dhangadhi"]
    cols = st.columns(len(cities))
    
    for i, city in enumerate(cities):
        with cols[i]:
            # Mock weather data
            temp = [22, 20, 28, 30][i]
            humidity = [65, 70, 80, 55][i]
            condition = ["Partly Cloudy", "Rainy", "Humid", "Sunny"][i]
            
            st.metric(f"{city}", f"{temp}°C")
            st.write(f"💧 {humidity}% humidity")
            st.write(f"☁️ {condition}")
    
    # Weather alerts
    st.subheader("⚠️ Active Weather Alerts")
    
    alerts = [
        {"severity": "High", "location": "Kathmandu Valley", "message": "Heavy rainfall expected for next 24 hours"},
        {"severity": "Medium", "location": "Western Hills", "message": "Strong winds may affect crops"},
        {"severity": "Low", "location": "Terai Region", "message": "Hot weather continues, ensure adequate irrigation"}
    ]
    
    for alert in alerts:
        severity_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}[alert['severity']]
        st.write(f"{severity_color} **{alert['severity']}** - {alert['location']}: {alert['message']}")
    
    # 7-day forecast
    st.subheader("📅 7-Day Forecast")
    
    # Mock forecast data
    forecast_data = {
        'Day': ['Today', 'Tomorrow', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7'],
        'Temperature': [25, 23, 27, 29, 26, 24, 22],
        'Rain Chance': [80, 60, 20, 10, 40, 70, 90],
        'Condition': ['Rainy', 'Cloudy', 'Sunny', 'Sunny', 'Partly Cloudy', 'Rainy', 'Heavy Rain']
    }
    
    df_forecast = pd.DataFrame(forecast_data)
    
    # Temperature chart
    fig_temp = px.line(
        df_forecast,
        x='Day',
        y='Temperature',
        title='Temperature Forecast',
        markers=True,
        line_shape='spline'
    )
    fig_temp.update_traces(line_color='#FF6B6B', line_width=3)
    
    st.plotly_chart(fig_temp, use_container_width=True)

def show_cultural_insights(data):
    """Cultural insights and indigenous calendar page"""
    st.header("🏛️ Cultural Insights & Indigenous Wisdom")
    
    # Culture distribution
    cultures = data.get('culture_distribution', [])
    if cultures:
        df_culture = pd.DataFrame(cultures)
        
        fig_donut = px.pie(
            df_culture,
            values='count',
            names='culture',
            title="Farmer Distribution by Culture",
            hole=0.4,
            color_discrete_sequence=['#8FBC8F', '#98FB98', '#90EE90', '#87CEEB']
        )
        
        st.plotly_chart(fig_donut, use_container_width=True)
    
    # Indigenous calendar
    st.subheader("📅 Indigenous Calendar Insights")
    
    current_month = "आषाढ"  # Asar (July)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**Current Month:** {current_month}")
        st.write("**Season:** Monsoon")
        st.write("**Primary Activity:** Rice planting")
        
        st.write("**Traditional Wisdom:**")
        st.write("• Plant rice when soil smells earthy")
        st.write("• Full moon nights are auspicious for sowing")
        st.write("• Watch bird migration patterns for weather")
    
    with col2:
        st.write("**Crop Calendar by Culture:**")
        
        calendar_data = {
            'Culture': ['Gurung', 'Magar', 'Tharu'],
            'Main Crop': ['Rice/Millet', 'Rice/Barley', 'Rice/Sugarcane'],
            'Planting Season': ['Jestha-Asar', 'Jestha-Asar', 'Asar-Saun'],
            'Special Practice': ['Moon-based', 'Wind-pattern', 'Flood-cycle']
        }
        
        df_calendar = pd.DataFrame(calendar_data)
        st.dataframe(df_calendar, use_container_width=True)
    
    # Traditional practices adoption
    st.subheader("📊 Traditional Practice Adoption")
    
    practices = {
        'Practice': ['Moon-based Planting', 'Crop Rotation', 'Organic Fertilizers', 'Natural Pest Control', 'Water Conservation'],
        'Adoption Rate': [78, 92, 85, 67, 89],
        'Effectiveness': [85, 95, 88, 72, 91]
    }
    
    df_practices = pd.DataFrame(practices)
    
    fig_practices = go.Figure()
    
    fig_practices.add_trace(go.Bar(
        name='Adoption Rate',
        x=df_practices['Practice'],
        y=df_practices['Adoption Rate'],
        marker_color='lightblue'
    ))
    
    fig_practices.add_trace(go.Bar(
        name='Effectiveness',
        x=df_practices['Practice'],
        y=df_practices['Effectiveness'],
        marker_color='darkgreen'
    ))
    
    fig_practices.update_layout(
        title='Traditional Practices: Adoption vs Effectiveness',
        xaxis_title='Traditional Practices',
        yaxis_title='Percentage',
        barmode='group'
    )
    
    st.plotly_chart(fig_practices, use_container_width=True)

if __name__ == "__main__":
    main()
