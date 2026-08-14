import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Smart Device Churn Analysis", layout="wide", page_icon="📱")

st.markdown("""
    <style>
    div[data-baseweb="popover"] ul {
        max-height: 300px;
        overflow-y: auto !important;
    }
    div[data-baseweb="popover"] ul::-webkit-scrollbar {
        width: 8px;
    }
    div[data-baseweb="popover"] ul::-webkit-scrollbar-thumb {
        background-color: #FF6B6B;
        border-radius: 4px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📱 Global Smart Device Sales & Customer Churn Analysis")
st.write("Analyzing customer purchase behavior and identifying churn drivers")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, '..', 'data', 'processed', 'mtn_churn_cleaned.csv'))

# ---- Sidebar Filters ----
st.sidebar.header("🔍 Filters")
selected_state = st.sidebar.selectbox("Select State", ["All"] + sorted(df['State'].unique().tolist()))
selected_device = st.sidebar.selectbox("Select Device", ["All"] + sorted(df['MTN Device'].unique().tolist()))

filtered_df = df.copy()
if selected_state != "All":
    filtered_df = filtered_df[filtered_df['State'] == selected_state]
if selected_device != "All":
    filtered_df = filtered_df[filtered_df['MTN Device'] == selected_device]

# ---- KPI Cards ----
col1, col2, col3, col4 = st.columns(4)
col1.metric("👥 Total Customers", len(filtered_df))
col2.metric("❌ Churned", int(filtered_df['Churn_Flag'].sum()))
col3.metric("📊 Churn Rate", f"{filtered_df['Churn_Flag'].mean()*100:.1f}%")
col4.metric("💰 Avg Revenue", f"₦{filtered_df['Total Revenue'].mean():,.0f}")

st.divider()

# ---- Tabs ----
tab1, tab2, tab3, tab4 = st.tabs(["📱 Device Analysis", "🗺️ Regional Analysis", "❓ Churn Reasons", "📈 Trends"])

with tab1:
    device_churn = filtered_df.groupby('MTN Device')['Churn_Flag'].mean().reset_index()
    device_churn['Churn_Flag'] = device_churn['Churn_Flag'] * 100
    fig1 = px.bar(device_churn, x='MTN Device', y='Churn_Flag',
                  labels={'Churn_Flag': 'Churn Rate (%)'}, color='Churn_Flag',
                  color_continuous_scale='Sunset', title="Churn Rate by Device Type", template='plotly_dark')
    st.plotly_chart(fig1, use_container_width=True,  config={'staticPlot': True})

with tab2:
    state_churn = filtered_df.groupby('State')['Churn_Flag'].mean().reset_index()
    state_churn['Churn_Flag'] = state_churn['Churn_Flag'] * 100
    state_churn = state_churn.sort_values('Churn_Flag', ascending=False).head(10)
    fig3 = px.bar(state_churn, x='Churn_Flag', y='State', orientation='h',
                  labels={'Churn_Flag': 'Churn Rate (%)', 'State': ''},
                  color='Churn_Flag', color_continuous_scale='Plasma', title="Top 10 States by Churn Rate", template='plotly_dark' )
    fig3.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig3, use_container_width=True, config={'staticPlot': True})

with tab3:
    churned_only = filtered_df[filtered_df['Customer Churn Status'] == 'Yes']
    reason_counts = churned_only['Reasons for Churn'].value_counts().reset_index()
    reason_counts.columns = ['Reason', 'Count']
    fig2 = px.bar(reason_counts, x='Count', y='Reason', orientation='h',
                  labels={'Count': 'Number of Customers', 'Reason': ''},
                  color='Count', color_continuous_scale='Viridis', title="Top Reasons for Churn", template='plotly_dark')
    fig2.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig2, use_container_width=True, config={'staticPlot': True})

with tab4:
    month_order = ['January', 'February', 'March']
    
    revenue_trend = filtered_df.groupby('Purchase Month')['Total Revenue'].sum().reindex(month_order).reset_index()
    fig4 = px.line(revenue_trend, x='Purchase Month', y='Total Revenue', 
                    markers=True, title="Monthly Revenue Trend",
                    template='plotly_dark')
    st.plotly_chart(fig4, use_container_width=True, config={'staticPlot': True})
    
    churn_trend = filtered_df.groupby('Purchase Month')['Churn_Flag'].mean().reindex(month_order).reset_index()
    churn_trend['Churn_Flag'] = churn_trend['Churn_Flag'] * 100
    fig5 = px.line(churn_trend, x='Purchase Month', y='Churn_Flag',
                    markers=True, title="Monthly Churn Rate Trend (%)",
                    template='plotly_dark', line_shape='linear')
    fig5.update_traces(line_color='#FF6B6B')
    st.plotly_chart(fig5, use_container_width=True,  config={'staticPlot': True})

st.divider()
st.write("### 📋 Filtered Data")
st.dataframe(filtered_df.head(20), use_container_width=True)