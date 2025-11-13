import streamlit as st
from agent import ask_gemini
from data_handler import load_data
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

# --- Page setup ---
st.set_page_config(
    page_title="🛍️ AI E-Commerce Analyst",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Sidebar (Model Settings) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2331/2331970.png", width=100)
    st.markdown("### ⚙️ Settings")

    model_choice = st.selectbox(
        "Gemini Model",
        ["models/gemini-2.5-flash", "models/gemini-2.5-pro"]
    )

    st.caption("💡 *Flash = faster, Pro = deeper reasoning*")

# --- Static Theme (Light) ---
bg_color = "#FFFFFF"
text_color = "#2C3E50"
card_bg = "#F8F9FA"
accent = "#2C5364"

st.markdown(f"""
    <style>
        body {{
            background-color: {bg_color};
            color: {text_color};
        }}
        .main-title {{
            background: linear-gradient(90deg, {accent}, #203A43, #0F2027);
            color: white;
            padding: 1.2rem;
            border-radius: 12px;
            text-align: center;
            font-size: 1.8rem;
            letter-spacing: 0.5px;
        }}
        [data-testid="stSidebar"] {{
            background-color: {card_bg};
        }}
        div.block-container {{
            padding-top: 2rem;
        }}
        /* --- Insight Box Styling --- */
        .insight-box {{
            background-color: #eef7f2;
            color: #1b1b1b;                /* ✅ Fix text visibility */
            border-left: 6px solid {accent};
            padding: 1rem 1.5rem;
            border-radius: 10px;
            line-height: 1.6;
            font-size: 1.05rem;
            font-weight: 500;
        }}
    </style>
""", unsafe_allow_html=True)


# --- Header ---
st.markdown('<div class="main-title">🧠 GenAI based Ecommerce Agent</div>', unsafe_allow_html=True)
st.caption("Interact with your Olist dataset and get real insights powered by **Gemini 2.5**.")

# --- Load dataset ---
try:
    df = load_data()
    st.success("✅ Dataset loaded successfully!")
except Exception as e:
    st.error(str(e))
    st.stop()

with st.expander("📂 View Sample Data", expanded=False):
    st.dataframe(df.head(10), use_container_width=True)

# --- Tabs: Chat / History ---
tab_chat, tab_history = st.tabs(["💬 Chat with Data", "📜 Insight History"])

# === TAB 1: CHAT ===
with tab_chat:
    st.subheader("Ask Questions About Your Data")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display recent messages
    for q in st.session_state.chat_history[-3:]:
        with st.container():
            st.markdown(f"🗨️ **You:** {q['question']}")
            st.markdown(f"🤖 **AI:** {q['answer']}")

    # Query input
    query = st.text_input("💬 Ask your question:")

    # Analyze
    if st.button("🔎 Analyze"):
        if not query.strip():
            st.warning("Please enter a question first.")
            st.stop()

        with st.spinner("Analyzing with Gemini..."):
            schema = ", ".join(df.columns)
            data_sample = df.sample(100, random_state=42).to_dict(orient="records")
            result = ask_gemini(query, schema, data_sample)

            insight = result.get("insight", "No response.")
            chart_type = result.get("suggested_plot", "none").lower()
            columns_to_plot = result.get("columns_to_plot", [])

            # Styled insight output
            st.markdown("### 🧠 Insight:")
            st.markdown(f'<div class="insight-box">{insight}</div>', unsafe_allow_html=True)

            st.session_state.chat_history.append({
                "timestamp": datetime.now().strftime("%H:%M:%S"),
                "question": query,
                "answer": insight
            })

            # --- Chart Rendering ---
            if chart_type != "none":
                st.markdown(f"### 📊 Suggested {chart_type.capitalize()} Chart")
                plt.figure()

                try:
                    cols = [c for c in columns_to_plot if c in df.columns]
                    if not cols:
                        numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
                        if len(numeric_cols) >= 2:
                            cols = numeric_cols[:2]
                        elif len(numeric_cols) == 1:
                            cols = [numeric_cols[0]]
                        else:
                            st.warning("No numeric columns found for visualization.")
                            st.stop()

                    sample = df[cols].dropna().head(20)

                    if chart_type == "bar":
                        sample.plot(kind="bar", x=cols[0], y=cols[-1], legend=False, color="#00ADB5")
                    elif chart_type == "line":
                        sample.plot(kind="line", x=cols[0], y=cols[-1], legend=False, color="#00ADB5")
                    elif chart_type == "pie":
                        sample.iloc[:, -1].value_counts().head(5).plot(
                            kind="pie", autopct='%1.1f%%', colors=["#00ADB5", "#00C6A7", "#008080", "#4ECDC4", "#1B9AAA"]
                        )

                    plt.title("")
                    st.pyplot(plt)

                except Exception as e:
                    st.info(f"⚠️ Unable to render chart: {e}")

# === TAB 2: HISTORY ===
with tab_history:
    st.subheader("🗂️ Past Insights")
    if len(st.session_state.chat_history) == 0:
        st.info("No insights yet. Ask a question in the Chat tab!")
    else:
        history_df = pd.DataFrame(st.session_state.chat_history)
        st.dataframe(history_df, use_container_width=True)
        csv = history_df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download Insights (CSV)", csv, "insights.csv", "text/csv")
