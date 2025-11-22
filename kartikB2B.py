import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime, timedelta

# ==========================================
# 1. Configuration & Styling
# ==========================================
st.set_page_config(
    page_title="KAM Intelligence Hub",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to mimic the React styling (Cards, shadows, clean fonts)
st.markdown("""
    <style>
        .main { background-color: #f8f9fa; }
        .stMetric {
            background-color: white;
            border: 1px solid #e5e7eb;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }
        .css-1r6slb0 { gap: 1rem; } /* Reduce gap between columns */
        .account-card {
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            border: 1px solid #e5e7eb;
            margin-bottom: 15px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }
        .risk-high { color: #ef4444; font-weight: bold; }
        .risk-med { color: #f59e0b; font-weight: bold; }
        .risk-low { color: #10b981; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. Mock Data Generation
# ==========================================

@st.cache_data
def get_accounts_data():
    return [
        {
            "id": 1, "name": "TechVision Global", "logo": "🏢", "segment": "Enterprise", "industry": "Technology",
            "value": 2400000, "displayValue": "$2.4M", "employees": "10,000+", "location": "San Francisco, CA",
            "country": "USA", "churnRisk": 82, "health": 35, "healthTrend": "declining",
            "accountManager": "Sarah Johnson", "csm": "Michael Chen",
            "products": ["Sales Cloud", "Service Cloud", "Platform"],
            "usageScore": 45, "adoptionRate": 52, "npsScore": -20,
            "supportTickets": 15, "expansionPotential": 850000, "competitors": ["Dynamics 365", "HubSpot"],
            "timeToRenewal": 45, "lastContact": "2 hours ago"
        },
        {
            "id": 2, "name": "FinanceHub Pro", "logo": "💰", "segment": "Enterprise", "industry": "Financial Services",
            "value": 1800000, "displayValue": "$1.8M", "employees": "5,000+", "location": "New York, NY",
            "country": "USA", "churnRisk": 15, "health": 85, "healthTrend": "improving",
            "accountManager": "Michael Torres", "csm": "Linda Park",
            "products": ["Sales Cloud", "Marketing Cloud", "Analytics"],
            "usageScore": 88, "adoptionRate": 91, "npsScore": 72,
            "supportTickets": 2, "expansionPotential": 1200000, "competitors": [],
            "timeToRenewal": 120, "lastContact": "Today"
        },
        {
            "id": 3, "name": "RetailMax Chain", "logo": "🛍️", "segment": "Mid-Market", "industry": "Retail",
            "value": 850000, "displayValue": "$850K", "employees": "2,500", "location": "Chicago, IL",
            "country": "USA", "churnRisk": 55, "health": 60, "healthTrend": "stable",
            "accountManager": "Jennifer Martinez", "csm": "Robert Kim",
            "products": ["Commerce Cloud", "Service Cloud"],
            "usageScore": 65, "adoptionRate": 68, "npsScore": 35,
            "supportTickets": 7, "expansionPotential": 450000, "competitors": ["Shopify Plus"],
            "timeToRenewal": 70, "lastContact": "3 days ago"
        },
        {
            "id": 4, "name": "HealthCare Plus", "logo": "🏥", "segment": "Enterprise", "industry": "Healthcare",
            "value": 3200000, "displayValue": "$3.2M", "employees": "15,000+", "location": "Boston, MA",
            "country": "USA", "churnRisk": 12, "health": 92, "healthTrend": "stable",
            "accountManager": "David Lee", "csm": "Emma Wilson",
            "products": ["Health Cloud", "Service Cloud", "Marketing Cloud"],
            "usageScore": 92, "adoptionRate": 89, "npsScore": 81,
            "supportTickets": 3, "expansionPotential": 1500000, "competitors": [],
            "timeToRenewal": 190, "lastContact": "Yesterday"
        },
        {
            "id": 5, "name": "EduTech Institute", "logo": "🎓", "segment": "Mid-Market", "industry": "Education",
            "value": 620000, "displayValue": "$620K", "employees": "1,500", "location": "Austin, TX",
            "country": "USA", "churnRisk": 38, "health": 72, "healthTrend": "improving",
            "accountManager": "Sarah Johnson", "csm": "James Miller",
            "products": ["Education Cloud", "Platform"],
            "usageScore": 75, "adoptionRate": 77, "npsScore": 58,
            "supportTickets": 4, "expansionPotential": 380000, "competitors": ["Canvas"],
            "timeToRenewal": 90, "lastContact": "Today"
        }
    ]

def get_trend_data(days=30):
    # Mock trend data generation
    dates = pd.date_range(end=datetime.now(), periods=12).strftime("%b %d").tolist()
    return pd.DataFrame({
        "period": dates,
        "health": [70 + np.random.randint(-10, 20) for _ in range(12)],
        "engagement": [60 + np.random.randint(-10, 30) for _ in range(12)],
        "usage": [65 + np.random.randint(-10, 25) for _ in range(12)]
    })

# ==========================================
# 3. State Management
# ==========================================
if 'view' not in st.session_state:
    st.session_state.view = 'overview'
if 'selected_account' not in st.session_state:
    st.session_state.selected_account = None

def set_view(view_name, account=None):
    st.session_state.view = view_name
    st.session_state.selected_account = account

# ==========================================
# 4. Helper Functions (Charts & Logic)
# ==========================================
def get_health_color(score):
    if score >= 80: return '#10b981' # Green
    if score >= 60: return '#f59e0b' # Orange
    return '#ef4444' # Red

def create_radar_chart(products):
    # Mock data for radar chart
    categories = ['Adoption', 'Satisfaction', 'Value', 'Support', 'Frequency']
    
    fig = go.Figure()
    
    for product in products:
        values = [np.random.randint(60, 100) for _ in range(5)]
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=product
        ))

    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=True,
        margin=dict(l=40, r=40, t=20, b=20),
        height=300
    )
    return fig

def create_trend_chart(data):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=data['period'], y=data['health'], mode='lines+markers', name='Health', line=dict(color='#10b981')))
    fig.add_trace(go.Scatter(x=data['period'], y=data['engagement'], mode='lines', name='Engagement', line=dict(color='#3b82f6')))
    fig.add_trace(go.Bar(x=data['period'], y=data['usage'], name='Usage', marker_color='#8b5cf6', opacity=0.3))
    
    fig.update_layout(
        title="Portfolio Trends (Last 30 Days)",
        height=300,
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig

# ==========================================
# 5. View Components
# ==========================================

def sidebar_filters(accounts_df):
    st.sidebar.title("🔍 Filters")
    search_query = st.sidebar.text_input("Search Account", "")
    
    segments = ["All"] + list(accounts_df['segment'].unique())
    selected_segment = st.sidebar.selectbox("Segment", segments)
    
    time_range = st.sidebar.selectbox("Time Range", ["Last 7 Days", "Last 30 Days", "Last 90 Days", "Last Year"], index=1)
    
    # Filter logic
    filtered_df = accounts_df.copy()
    if search_query:
        filtered_df = filtered_df[filtered_df['name'].str.contains(search_query, case=False) | filtered_df['industry'].str.contains(search_query, case=False)]
    if selected_segment != "All":
        filtered_df = filtered_df[filtered_df['segment'] == selected_segment]
        
    return filtered_df

def overview_dashboard(filtered_accounts):
    # --- Top Metrics ---
    col1, col2, col3, col4 = st.columns(4)
    
    total_arr = filtered_accounts['value'].sum()
    avg_health = filtered_accounts['health'].mean()
    risk_revenue = filtered_accounts[filtered_accounts['churnRisk'] > 60]['value'].sum()
    expansion_pot = filtered_accounts['expansionPotential'].sum()

    col1.metric("Total Portfolio ARR", f"${total_arr/1000000:.2f}M", "+12.5%")
    col2.metric("Avg Health Score", f"{avg_health:.0f}%", "-3.2%", delta_color="inverse")
    col3.metric("Revenue at Risk", f"${risk_revenue/1000000:.1f}M", "Critical", delta_color="inverse")
    col4.metric("Expansion Pipeline", f"${expansion_pot/1000000:.1f}M", "High Potential")

    # --- AI Insights ---
    st.markdown("### 🧠 AI-Powered Intelligence")
    with st.container():
        # Using columns for insights to look like cards
        ic1, ic2, ic3, ic4 = st.columns(4)
        with ic1:
            st.error("**Critical: TechVision Global**\n\nChurn signals detected. $2.4M at risk.\n\n*Confidence: 94%*")
        with ic2:
            st.success("**Opportunity: FinanceHub Pro**\n\nReady for upsell based on usage.\n\n*Confidence: 87%*")
        with ic3:
            st.warning("**Warning: RetailMax Chain**\n\nNeeds attention before renewal.\n\n*Confidence: 76%*")
        with ic4:
            st.info("**Success: HealthCare Plus**\n\nNew champion identified.\n\n*Confidence: 91%*")

    # --- Charts Section ---
    st.markdown("---")
    c1, c2 = st.columns([2, 1])
    
    with c1:
        # Trend Chart
        trend_df = get_trend_data()
        st.plotly_chart(create_trend_chart(trend_df), use_container_width=True)
        
    with c2:
        # Pie Chart for Health
        st.subheader("Health Distribution")
        health_bins = [0, 60, 80, 100]
        health_labels = ['At Risk', 'Moderate', 'Healthy']
        filtered_accounts['health_category'] = pd.cut(filtered_accounts['health'], bins=health_bins, labels=health_labels)
        pie_data = filtered_accounts['health_category'].value_counts().reset_index()
        pie_data.columns = ['Category', 'Count']
        
        fig_pie = px.pie(pie_data, values='Count', names='Category', 
                         color='Category',
                         color_discrete_map={'Healthy':'#10b981', 'Moderate':'#f59e0b', 'At Risk':'#ef4444'},
                         hole=0.4)
        fig_pie.update_layout(height=300, margin=dict(l=20, r=20, t=0, b=20))
        st.plotly_chart(fig_pie, use_container_width=True)

    # --- Account List ---
    st.markdown("### 📂 Account Portfolio")
    
    # Header row
    cols = st.columns([1, 3, 2, 2, 2, 2, 1])
    fields = ["", "Name", "ARR", "Health", "Risk", "Next Action", "Action"]
    for col, field in zip(cols, fields):
        col.markdown(f"**{field}**")
        
    st.markdown("---")

    # Account Rows
    for index, row in filtered_accounts.iterrows():
        ac1, ac2, ac3, ac4, ac5, ac6, ac7 = st.columns([1, 3, 2, 2, 2, 2, 1])
        
        ac1.markdown(f"<div style='font-size:24px'>{row['logo']}</div>", unsafe_allow_html=True)
        ac2.markdown(f"**{row['name']}**\n\n<span style='color:grey; font-size:0.8em'>{row['industry']}</span>", unsafe_allow_html=True)
        ac3.write(row['displayValue'])
        
        # Health Color Logic
        h_color = get_health_color(row['health'])
        ac4.markdown(f"<span style='color:{h_color}; font-weight:bold'>{row['health']}%</span>", unsafe_allow_html=True)
        
        # Risk Logic
        r_color = "#ef4444" if row['churnRisk'] > 60 else "#10b981" if row['churnRisk'] < 30 else "#f59e0b"
        ac5.markdown(f"<span style='color:{r_color}'>{row['churnRisk']}%</span>", unsafe_allow_html=True)
        
        # Action logic (simple text based on risk)
        action = "Needs Attention" if row['churnRisk'] > 50 else "Upsell" if row['health'] > 80 else "Review"
        ac6.write(action)
        
        if ac7.button("View", key=f"btn_{row['id']}"):
            set_view('detail', row)
            st.rerun()
            
        st.markdown("<hr style='margin: 5px 0; border-top: 1px solid #eee;'>", unsafe_allow_html=True)

def account_detail_view(account):
    # Back Button
    if st.button("← Back to Portfolio"):
        set_view('overview')
        st.rerun()

    # Header
    with st.container():
        h1, h2 = st.columns([3, 1])
        with h1:
            st.title(f"{account['logo']} {account['name']}")
            st.markdown(f"📍 {account['location']} | 🌍 {account['country']} | 👥 {account['employees']}")
            st.caption(f"Industry: {account['industry']} | Segment: {account['segment']}")
        with h2:
            st.metric("Annual Contract Value", account['displayValue'])
            c1, c2 = st.columns(2)
            c1.button("📞 Contact", use_container_width=True)
            c2.button("📅 QBR", use_container_width=True)

    st.markdown("---")

    # Key Metrics Bar
    m1, m2, m3, m4, m5, m6 = st.columns(6)
    m1.metric("Health Score", f"{account['health']}%", delta_color="off")
    m2.metric("Churn Risk", f"{account['churnRisk']}%", delta_color="inverse")
    m3.metric("NPS", f"{account['npsScore']}")
    m4.metric("Adoption", f"{account['adoptionRate']}%")
    m5.metric("Tickets", f"{account['supportTickets']}")
    m6.metric("Renewal In", f"{account['timeToRenewal']} days")

    # Charts
    st.markdown("### Performance & Engagement")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Product Performance")
        fig_radar = create_radar_chart(account['products'])
        st.plotly_chart(fig_radar, use_container_width=True)
        
    with col2:
        st.subheader("Stakeholder Engagement (Mock Data)")
        # Mock Engagement Data
        eng_data = pd.DataFrame({
            "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "Emails": [45, 52, 48, 61, 55, 58],
            "Calls": [23, 28, 25, 32, 30, 35],
            "Meetings": [8, 10, 12, 9, 11, 14]
        })
        fig_area = px.area(eng_data, x="Month", y=["Emails", "Calls", "Meetings"], 
                           color_discrete_sequence=['#3b82f6', '#10b981', '#8b5cf6'])
        fig_area.update_layout(height=300, margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig_area, use_container_width=True)

    # Stakeholders & Action Plan
    c3, c4 = st.columns(2)
    
    with c3:
        st.subheader("Stakeholders")
        stakeholders = [
            {"name": "John Davis", "role": "CTO", "sentiment": "High", "influence": "Champion"},
            {"name": "Sarah Miller", "role": "CFO", "sentiment": "Low", "influence": "Buyer"},
            {"name": "Mike Chen", "role": "VP Sales", "sentiment": "Med", "influence": "User"}
        ]
        for s in stakeholders:
            with st.expander(f"{s['name']} - {s['role']}"):
                st.write(f"**Influence:** {s['influence']}")
                st.write(f"**Sentiment:** {s['sentiment']}")
                st.progress(0.8 if s['sentiment']=="High" else 0.5 if s['sentiment']=="Med" else 0.3)

    with c4:
        st.subheader("⚡ Recommended Action Plan")
        with st.container():
            st.markdown("""
            <div style="background-color:#eff6ff; padding:15px; border-radius:5px; border-left: 5px solid #3b82f6;">
                <b>Immediate (This Week)</b>
                <ul style="margin-bottom:0">
                    <li>Address open support tickets ({})</li>
                    <li>Schedule executive check-in</li>
                </ul>
            </div>
            <div style="margin-top:10px; background-color:#fefce8; padding:15px; border-radius:5px; border-left: 5px solid #f59e0b;">
                <b>Short-term (30 Days)</b>
                <ul style="margin-bottom:0">
                    <li>Conduct QBR session</li>
                    <li>Present expansion proposal (${:,.0f})</li>
                </ul>
            </div>
            """.format(account['supportTickets'], account['expansionPotential']), unsafe_allow_html=True)

# ==========================================
# 6. Main App Execution
# ==========================================

def main():
    # Sidebar
    st.sidebar.image("https://img.icons8.com/color/96/000000/brain--v1.png", width=50)
    st.sidebar.markdown("## KAM Intelligence Hub")
    
    accounts_data = get_accounts_data()
    accounts_df = pd.DataFrame(accounts_data)
    
    # Global logic
    filtered_accounts = sidebar_filters(accounts_df)
    
    # Notifications Dropdown (Simulated)
    with st.sidebar.expander("🔔 Notifications (4)"):
        st.warning("TechVision: 3 new tickets")
        st.success("FinanceHub: Contract expanded")
        st.info("RetailMax: QBR next week")

    # Main Content Switcher
    if st.session_state.view == 'overview':
        overview_dashboard(filtered_accounts)
    elif st.session_state.view == 'detail' and st.session_state.selected_account is not None:
        account_detail_view(st.session_state.selected_account)
    else:
        # Fallback
        set_view('overview')
        st.rerun()

if __name__ == "__main__":
    main()