import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page Setup ---
st.set_page_config(page_title="Smart Expense Splitter 💸", page_icon="💰", layout="centered")

st.markdown("""
    <style>
        .main {
            background-color: #f8fafc;
            color: #0f172a;
            font-family: 'Poppins', sans-serif;
        }
        .stApp {
            background-color: #f0f4f8;
        }
        .title {
            text-align: center;
            font-size: 2.3rem;
            color: #1e3a8a;
            font-weight: 700;
        }
        .subtitle {
            text-align: center;
            font-size: 1.1rem;
            color: #475569;
        }
        .result-box {
            background-color: white;
            padding: 20px;
            border-radius: 20px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='title'>💸 Smart Expense Splitter</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Easily calculate and visualize shared monthly expenses</p>", unsafe_allow_html=True)

# --- Input Section ---
st.write("### Enter Monthly Details")

num_people = st.number_input("👥 Number of People", min_value=1, step=1)

people = []
for i in range(num_people):
    with st.expander(f"👤 Person {i+1} Details"):
        name = st.text_input(f"Name of Person {i+1}", key=f"name_{i}")
        food = st.number_input(f"{name or f'Person {i+1}'}'s Food Expense (PKR)", min_value=0, step=500, key=f"food_{i}")
        people.append({"name": name or f"Person {i+1}", "food": food})

electricity_units = st.number_input("⚡ Electricity Units Used", min_value=0, step=10)
unit_price = st.number_input("💡 Price per Unit (PKR)", min_value=0, step=1)
rent = st.number_input("🏠 Rent of Room (PKR)", min_value=0, step=1000)

# --- Calculation ---
if st.button("🔍 Calculate"):
    total_electricity = electricity_units * unit_price
    total_food = sum(p["food"] for p in people)
    total_expense = total_food + rent + total_electricity

    per_person_share = total_expense / num_people
    rent_share = rent / num_people
    electricity_share = total_electricity / num_people

    for p in people:
        p["total"] = p["food"] + rent_share + electricity_share

    df = pd.DataFrame(people)

    st.markdown("### 💰 Expense Summary")
    st.markdown('<div class="result-box">', unsafe_allow_html=True)
    st.dataframe(df.style.format({"food": "₨{:.0f}", "total": "₨{:.0f}"}))
    st.markdown('</div>', unsafe_allow_html=True)

    # --- Charts ---
    st.write("### 📊 Visual Breakdown")

    # Pie chart for total contribution
    fig1 = px.pie(df, names="name", values="total", title="Each Person's Total Contribution", color_discrete_sequence=px.colors.sequential.Tealgrn)
    st.plotly_chart(fig1, use_container_width=True)

    # Bar chart for food expense
    fig2 = px.bar(df, x="name", y="food", text="food", title="Individual Food Expenses", color="name", color_discrete_sequence=px.colors.sequential.Viridis)
    fig2.update_traces(texttemplate='₨%{text:.0f}', textposition='outside')
    fig2.update_layout(yaxis_title="Food Expense (PKR)", xaxis_title="", showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)

    st.success(f"✅ Total Monthly Expense: ₨{total_expense:,.0f}")
    st.info(f"Each person’s equal share (excluding food differences): ₨{per_person_share:,.0f}")

st.markdown("---")
st.markdown("<p style='text-align:center;color:#64748b;'>Built with ❤️ in Streamlit</p>", unsafe_allow_html=True)
