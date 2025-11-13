# 🛍️ GenAI-Powered E-commerce Insight Agent

An interactive **AI Data Analyst** built with **Google Gemini 2.5** and **Streamlit**.  
Ask natural language questions about your **Olist e-commerce dataset**, and watch the app generate insights, charts, and summaries in real-time — all powered by generative AI.

---

## 🌟 Highlights

- 💬 **Chat with your data** — get intelligent insights using Gemini
- 📊 **Auto-generated visualizations** (bar, line, pie)
- 📂 **Smart data integration** — merges Olist order, item, and product datasets
- 🧠 **Memory-enabled** — keeps your recent insights in history
- 🎨 **Clean, modern UI** with gradient themes and custom styling

---

## 🚀 Getting Started

### 1️⃣ Prerequisites

Make sure you have:

- Python 3.9+
- A valid **Google Gemini API key**

### 2️⃣ Installation

Clone or download this repository, then open a terminal inside the folder:

```bash
pip install -r requirements.txt
```

### 3️⃣ Add Your API Key

Create a `.env` file in the project root:

```bash
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 4️⃣ Prepare the Data

Create a folder named `data` and place the following CSVs inside it:

```
data/
 ├── olist_orders_dataset.csv
 ├── olist_order_items_dataset.csv
 └── olist_products_dataset.csv
```

_(You can download these from the official Olist dataset on Kaggle.)_

### 5️⃣ Run the App

Start the Streamlit application:

```bash
streamlit run app.py
```

Then visit 👉 **http://localhost:8501**

---

## 🧩 Project Architecture

![Architecture Diagram](Architecture_diagram.png)

```
📁 project/
 ├── app.py              # Streamlit UI + Chat logic
 ├── agent.py            # Gemini integration and query orchestration
 ├── data_handler.py     # Data loading and merging logic
 ├── requirements.txt    # Python dependencies
 ├── .env                # (Your API key here)
 └── data/               # Local CSV data folder
```

### 🧠 Workflow Overview

1. **Data Loading (`data_handler.py`)**

   - Validates and loads the three Olist CSV datasets.
   - Merges them into a unified DataFrame for analysis.

2. **User Query (`app.py`)**

   - Users ask natural questions like _“Which product category has the highest sales?”_
   - A data sample and schema are extracted.

3. **AI Analysis (`agent.py`)**

   - The query, schema, and sample data are sent to **Google Gemini 2.5 Flash/Pro**.
   - Gemini responds with:
     - An **insight** (numeric or textual)
     - A **suggested chart type** (bar, line, pie)
     - **Columns to visualize**

4. **Visualization**
   - The app automatically plots the chart using Matplotlib.
   - Insights are stored in session state for quick history access.

---

## 💡 Design Decisions

- **Streamlit for UI** → Simple, fast, and highly interactive front-end.
- **Google Gemini 2.5** → Chosen for its structured output and advanced reasoning.
- **Session Memory** → Stores user queries and responses in real-time.
- **Dynamic Charting** → AI-driven choice of visualization type.
- **Fail-Safe Error Handling** → Graceful fallbacks when charts or responses fail.

---

## 🔮 Future Enhancements

If given more time, I’d expand the project by:

- 🗂️ **Multi-dataset support** — allow users to upload and analyze their own data.
- 🤖 **Advanced natural language querying** — e.g., filters, time-based trends, and correlations.
- 📈 **More chart options** — scatterplots, heatmaps, and dashboards.
- 💾 **Persistent database** — store past insights for long-term analysis.
- ☁️ **Deploy on Streamlit Cloud or Hugging Face Spaces** for public access.

---

## 🧪 Example Questions

Try asking:

- “What is the average delivery time per product category?”
- “Show me the top 5 best-selling products.”
- “Which state has the most orders?”
- “How do sales change month over month?”

---

## 👨‍💻 Tech Stack

| Component     | Technology                      |
| ------------- | ------------------------------- |
| Frontend UI   | Streamlit                       |
| Backend AI    | Google Gemini 2.5 (Flash / Pro) |
| Data Handling | Pandas                          |
| Visualization | Matplotlib                      |
| Environment   | Python 3.9+, dotenv             |

---

## 📜 License

This project is for educational and research purposes only.  
Developed with ❤️ by Sneha Kondawar.

---

### ✨ “Turn raw data into conversation-ready insights.” ✨
