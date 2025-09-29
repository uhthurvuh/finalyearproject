import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time

# Page configuration
st.set_page_config(
    page_title="Smart Resource Conservation System",
    page_icon="🏠",
    layout="wide"
)

# Custom CSS for better appearance
st.markdown("""
<style>
    .main { padding: 1rem; }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white; padding: 1rem; border-radius: 10px;
        margin: 0.5rem 0; text-align: center;
    }
    .success-box {
        background: #d4edda; border: 1px solid #c3e6cb;
        border-radius: 10px; padding: 1rem; margin: 1rem 0;
    }
    .warning-box {
        background: #fff3cd; border: 1px solid #ffeaa7;
        border-radius: 10px; padding: 1rem; margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'appliance_data' not in st.session_state:
    st.session_state.appliance_data = {
        'Washing Machine': {'energy': 0.5, 'water': 50, 'status': 'off', 'efficiency': 85},
        'Dishwasher': {'energy': 1.0, 'water': 20, 'status': 'off', 'efficiency': 78},
        'Refrigerator': {'energy': 0.15, 'water': 0, 'status': 'on', 'efficiency': 92},
        'Air Conditioner': {'energy': 1.5, 'water': 0, 'status': 'off', 'efficiency': 80},
        'Water Heater': {'energy': 3.0, 'water': 0, 'status': 'off', 'efficiency': 75},
        'Smart TV': {'energy': 0.2, 'water': 0, 'status': 'off', 'efficiency': 88}
    }

if 'optimization_applied' not in st.session_state:
    st.session_state.optimization_applied = False

# Helper Functions


def calculate_cost(energy_kwh, water_liters):
    """Calculate utility costs"""
    energy_cost = energy_kwh * 0.12  # $0.12 per kWh
    water_cost = water_liters * 0.003  # $0.003 per liter
    return energy_cost + water_cost


def get_current_consumption():
    """Get current total consumption"""
    total_energy = sum(data['energy'] for data in st.session_state.appliance_data.values(
    ) if data['status'] == 'on')
    total_water = sum(data['water'] for data in st.session_state.appliance_data.values(
    ) if data['status'] == 'on')
    return total_energy, total_water


def predict_consumption(appliance, hours, temperature, occupancy):
    """Simple ML prediction (simulated for demo)"""
    base_data = st.session_state.appliance_data[appliance]
    base_energy = base_data['energy']
    base_water = base_data['water']

    # Factor in environmental conditions
    temp_factor = 1.2 if temperature > 30 else 1.0 if temperature > 20 else 0.9
    occupancy_factor = 1 + (occupancy - 1) * 0.1
    time_factor = 1.3 if 17 <= datetime.now().hour <= 21 else 1.0  # Peak hours

    predicted_energy = base_energy * hours * \
        temp_factor * occupancy_factor * time_factor
    predicted_water = base_water * hours * occupancy_factor

    return predicted_energy, predicted_water


def generate_optimization_tips():
    """Generate smart optimization recommendations"""
    tips = []
    total_energy, total_water = get_current_consumption()

    if total_energy > 3.0:
        tips.append(
            "🌙 Schedule high-energy appliances during off-peak hours (11 PM - 6 AM) - Save 25%")

    if total_water > 30:
        tips.append(
            "💧 Use eco-mode on washing machine and dishwasher - Save 20% water")

    active_appliances = [name for name, data in st.session_state.appliance_data.items(
    ) if data['status'] == 'on']
    if len(active_appliances) > 3:
        tips.append(
            "⚡ Avoid running multiple high-energy appliances simultaneously - Reduce peak demand")

    low_efficiency = [name for name, data in st.session_state.appliance_data.items(
    ) if data['efficiency'] < 80]
    if low_efficiency:
        tips.append(
            f"🔧 Consider upgrading {', '.join(low_efficiency)} for better efficiency")

    if not tips:
        tips.append("✅ Your current usage is optimized! Keep up the good work!")

    return tips


def generate_sample_data():
    """Generate sample historical data for charts"""
    dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
    energy_data = 15 + 5 * \
        np.sin(np.arange(30) * 2 * np.pi / 7) + np.random.normal(0, 2, 30)
    water_data = 200 + 50 * \
        np.sin(np.arange(30) * 2 * np.pi / 7) + np.random.normal(0, 20, 30)

    return pd.DataFrame({
        'Date': dates,
        'Energy (kWh)': np.maximum(energy_data, 0),
        'Water (L)': np.maximum(water_data, 0),
        'Cost ($)': [calculate_cost(e, w) for e, w in zip(energy_data, water_data)]
    })

# Main App


def main():
    # Header
    st.title("🏠 Smart Resource Conservation System")
    st.markdown("### *AI-Powered Energy & Water Management for Smart Homes*")

    # Sidebar
    st.sidebar.title("🎛️ Control Panel")
    page = st.sidebar.selectbox(
        "Choose Module",
        ["🏠 Dashboard", "🔮 AI Predictor",
            "⚡ Smart Control", "📊 Analytics", "🤖 Optimizer"]
    )

    if page == "🏠 Dashboard":
        show_dashboard()
    elif page == "🔮 AI Predictor":
        show_predictor()
    elif page == "⚡ Smart Control":
        show_control()
    elif page == "📊 Analytics":
        show_analytics()
    elif page == "🤖 Optimizer":
        show_optimizer()


def show_dashboard():
    """Main dashboard with real-time metrics"""
    st.header("📊 Real-Time Dashboard")

    # Current consumption metrics
    total_energy, total_water = get_current_consumption()
    daily_energy = total_energy * 24
    daily_water = total_water * 24
    monthly_cost = calculate_cost(daily_energy * 30, daily_water * 30)

    # Metrics display
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>⚡ Current Energy</h3>
            <h2>{total_energy:.1f} kW</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>💧 Current Water</h3>
            <h2>{total_water:.0f} L/hr</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🔋 Daily Energy</h3>
            <h2>{daily_energy:.1f} kWh</h2>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h3>💰 Monthly Cost</h3>
            <h2>${monthly_cost:.2f}</h2>
        </div>
        """, unsafe_allow_html=True)

    # Appliance Status
    st.subheader("🔧 Appliance Status")

    status_data = []
    for name, data in st.session_state.appliance_data.items():
        current_energy = data['energy'] if data['status'] == 'on' else 0
        status_data.append({
            'Appliance': name,
            'Status': '🟢 ON' if data['status'] == 'on' else '🔴 OFF',
            'Energy (kW)': current_energy,
            'Water (L/hr)': data['water'] if data['status'] == 'on' else 0,
            'Efficiency': f"{data['efficiency']}%"
        })

    df_status = pd.DataFrame(status_data)
    st.dataframe(df_status, use_container_width=True, hide_index=True)

    # System Health
    st.subheader("🏥 System Health")

    avg_efficiency = np.mean([data['efficiency']
                             for data in st.session_state.appliance_data.values()])
    active_count = sum(
        1 for data in st.session_state.appliance_data.values() if data['status'] == 'on')

    col1, col2 = st.columns(2)

    with col1:
        if total_energy > 4.0:
            st.markdown(
                '<div class="warning-box">⚠️ High energy consumption detected!</div>', unsafe_allow_html=True)
        else:
            st.markdown(
                '<div class="success-box">✅ Energy consumption within normal range</div>', unsafe_allow_html=True)

    with col2:
        if avg_efficiency < 80:
            st.markdown(
                '<div class="warning-box">🔧 Some appliances need efficiency tuning</div>', unsafe_allow_html=True)
        else:
            st.markdown(
                '<div class="success-box">✅ All appliances operating efficiently</div>', unsafe_allow_html=True)


def show_predictor():
    """AI-powered consumption predictor"""
    st.header("🔮 AI Consumption Predictor")
    st.markdown("*Predict energy and water usage using machine learning*")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📝 Input Parameters")

        appliance = st.selectbox("Select Appliance", list(
            st.session_state.appliance_data.keys()))
        hours = st.slider("Usage Hours", 0.5, 12.0, 2.0, 0.5)
        temperature = st.slider("Temperature (°C)", 15, 40, 25)
        occupancy = st.slider("Number of People", 1, 6, 3)

        if st.button("🚀 Predict Consumption", type="primary"):
            with st.spinner("🧠 AI analyzing..."):
                time.sleep(1)  # Simulate processing

                predicted_energy, predicted_water = predict_consumption(
                    appliance, hours, temperature, occupancy)

                st.session_state.prediction_results = {
                    'appliance': appliance,
                    'energy': predicted_energy,
                    'water': predicted_water,
                    'cost': calculate_cost(predicted_energy, predicted_water)
                }

    with col2:
        st.subheader("🎯 Prediction Results")

        if 'prediction_results' in st.session_state:
            results = st.session_state.prediction_results

            st.success("### 📊 AI Predictions")

            # Results metrics
            col_a, col_b = st.columns(2)

            with col_a:
                st.metric("⚡ Energy", f"{results['energy']:.2f} kWh")
                st.metric("💧 Water", f"{results['water']:.0f} L")

            with col_b:
                st.metric("💰 Cost", f"${results['cost']:.2f}")

                # Efficiency rating
                base_data = st.session_state.appliance_data[results['appliance']]
                st.metric("⭐ Efficiency", f"{base_data['efficiency']}%")

            # Optimization suggestions
            st.subheader("💡 Smart Suggestions")

            if results['energy'] > 2.0:
                st.info(
                    "🌙 Consider running during off-peak hours for 25% cost savings")

            if results['water'] > 30:
                st.info("💧 Enable eco-mode to reduce water usage by 20%")

            if base_data['efficiency'] < 85:
                st.info(
                    "🔧 This appliance could benefit from efficiency optimization")

            # Comparison chart
            base_energy = base_data['energy'] * hours
            base_water = base_data['water'] * hours

            comparison_data = pd.DataFrame({
                'Metric': ['Energy (kWh)', 'Water (L)'],
                'Baseline': [base_energy, base_water],
                'AI Predicted': [results['energy'], results['water']]
            })

            fig = px.bar(comparison_data, x='Metric', y=['Baseline', 'AI Predicted'],
                         title="Baseline vs AI Predicted Consumption", barmode='group')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info(
                "👈 Enter parameters and click 'Predict Consumption' to see AI results")


def show_control():
    """Smart appliance control panel"""
    st.header("⚡ Smart Appliance Control")
    st.markdown("*Control and monitor your home appliances*")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🎛️ Appliance Controls")

        for appliance, data in st.session_state.appliance_data.items():
            st.markdown(f"### {appliance}")

            col_a, col_b, col_c = st.columns(3)

            with col_a:
                new_status = st.selectbox(
                    f"Status",
                    ['on', 'off'],
                    index=0 if data['status'] == 'on' else 1,
                    key=f"{appliance}_status"
                )
                st.session_state.appliance_data[appliance]['status'] = new_status

            with col_b:
                st.write(f"Energy: {data['energy']} kW")
                st.write(f"Water: {data['water']} L/hr")

            with col_c:
                efficiency = st.slider(
                    "Efficiency %",
                    60, 95,
                    data['efficiency'],
                    key=f"{appliance}_eff"
                )
                st.session_state.appliance_data[appliance]['efficiency'] = efficiency

            st.divider()

    with col2:
        st.subheader("📊 Live Monitoring")

        # Real-time consumption gauge
        total_energy, total_water = get_current_consumption()

        # Energy gauge
        fig_energy = go.Figure(go.Indicator(
            mode="gauge+number",
            value=total_energy,
            title={'text': "Energy Consumption (kW)"},
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={
                'axis': {'range': [None, 6]},
                'bar': {'color': "darkgreen"},
                'steps': [
                    {'range': [0, 2], 'color': "lightgreen"},
                    {'range': [2, 4], 'color': "yellow"},
                    {'range': [4, 6], 'color': "red"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 5
                }
            }
        ))

        fig_energy.update_layout(height=250)
        st.plotly_chart(fig_energy, use_container_width=True)

        # Water gauge
        fig_water = go.Figure(go.Indicator(
            mode="gauge+number",
            value=total_water,
            title={'text': "Water Usage (L/hr)"},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 30], 'color': "lightblue"},
                    {'range': [30, 60], 'color': "orange"},
                    {'range': [60, 100], 'color': "red"}
                ]
            }
        ))

        fig_water.update_layout(height=250)
        st.plotly_chart(fig_water, use_container_width=True)

        # Status summary
        active_appliances = [name for name, data in st.session_state.appliance_data.items(
        ) if data['status'] == 'on']
        st.write(f"**Active Appliances:** {len(active_appliances)}")
        if active_appliances:
            st.write("• " + "\n• ".join(active_appliances))


def show_analytics():
    """Analytics and historical data"""
    st.header("📊 Analytics Dashboard")
    st.markdown("*Historical trends and consumption analysis*")

    # Generate sample data
    df = generate_sample_data()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Consumption Trends")

        fig1 = px.line(df, x='Date', y=['Energy (kWh)', 'Water (L)'],
                       title="30-Day Consumption History")
        st.plotly_chart(fig1, use_container_width=True)

        st.subheader("💰 Cost Analysis")

        fig2 = px.bar(df, x='Date', y='Cost ($)',
                      title="Daily Cost Breakdown")
        st.plotly_chart(fig2, use_container_width=True)

    with col2:
        st.subheader("📊 Summary Statistics")

        st.metric("📅 Average Daily Energy",
                  f"{df['Energy (kWh)'].mean():.1f} kWh")
        st.metric("💧 Average Daily Water", f"{df['Water (L)'].mean():.0f} L")
        st.metric("💵 Average Daily Cost", f"${df['Cost ($)'].mean():.2f}")

        st.subheader("🎯 Efficiency Breakdown")

        # Appliance efficiency chart
        appliances = list(st.session_state.appliance_data.keys())
        efficiencies = [data['efficiency']
                        for data in st.session_state.appliance_data.values()]

        fig3 = px.bar(x=appliances, y=efficiencies,
                      title="Appliance Efficiency Ratings",
                      labels={'x': 'Appliance', 'y': 'Efficiency %'})
        fig3.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig3, use_container_width=True)

        # Peak usage analysis
        st.subheader("⏰ Peak Usage Analysis")
        hours = list(range(24))
        usage_pattern = [0.3 + 0.7 * (1 if 6 <= h <= 22 else 0.2) +
                         0.3 * (1 if 17 <= h <= 21 else 0) for h in hours]

        fig4 = go.Figure()
        fig4.add_trace(go.Scatter(x=hours, y=usage_pattern, mode='lines+markers',
                                  name='Usage Pattern', line=dict(color='blue', width=3)))
        fig4.update_layout(title="Typical Daily Usage Pattern",
                           xaxis_title="Hour of Day",
                           yaxis_title="Relative Usage")
        st.plotly_chart(fig4, use_container_width=True)


def show_optimizer():
    """AI-powered optimization recommendations"""
    st.header("🤖 AI Smart Optimizer")
    st.markdown(
        "*Get intelligent recommendations to optimize your resource consumption*")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧠 Current System Analysis")

        total_energy, total_water = get_current_consumption()
        avg_efficiency = np.mean(
            [data['efficiency'] for data in st.session_state.appliance_data.values()])
        active_count = sum(
            1 for data in st.session_state.appliance_data.values() if data['status'] == 'on')

        # System metrics
        st.metric("⚡ Current Energy Usage", f"{total_energy:.1f} kW")
        st.metric("💧 Current Water Usage", f"{total_water:.0f} L/hr")
        st.metric("⭐ Average Efficiency", f"{avg_efficiency:.1f}%")
        st.metric("🔌 Active Appliances", active_count)

        if st.button("🔍 Run AI Analysis", type="primary"):
            with st.spinner("🧠 AI analyzing your consumption patterns..."):
                time.sleep(2)  # Simulate AI processing
                st.session_state.optimization_applied = True
                st.success("✅ Analysis complete!")

    with col2:
        st.subheader("💡 Smart Recommendations")

        tips = generate_optimization_tips()

        for i, tip in enumerate(tips):
            st.info(tip)

            if st.button(f"Apply Optimization {i+1}", key=f"apply_{i}"):
                st.success("✅ Optimization applied successfully!")
                st.balloons()

        st.subheader("💰 Potential Savings")

        # Calculate potential savings
        current_monthly_cost = calculate_cost(
            total_energy * 24 * 30, total_water * 24 * 30)
        optimized_energy = total_energy * 0.8  # 20% reduction
        optimized_water = total_water * 0.85   # 15% reduction
        optimized_monthly_cost = calculate_cost(
            optimized_energy * 24 * 30, optimized_water * 24 * 30)
        monthly_savings = current_monthly_cost - optimized_monthly_cost

        st.metric("💵 Monthly Savings", f"${monthly_savings:.2f}")
        st.metric("📅 Yearly Savings", f"${monthly_savings * 12:.2f}")

        # Savings visualization
        savings_data = pd.DataFrame({
            'Category': ['Current Cost', 'Optimized Cost'],
            'Monthly Cost ($)': [current_monthly_cost, optimized_monthly_cost]
        })

        fig = px.bar(savings_data, x='Category', y='Monthly Cost ($)',
                     title="Cost Comparison: Current vs Optimized")
        st.plotly_chart(fig, use_container_width=True)


if __name__ == "__main__":
    main()
