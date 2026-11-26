import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time

# -------------------------
# Load Environment Variables
# -------------------------
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="AI SQL Query Generator",
    page_icon="🤖",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.block-container {
    padding-top: 4rem;
}

.hero {
    text-align: center;
    padding: 20px;
    border-radius: 15px;
    background: linear-gradient(135deg,#0f172a,#1e293b);
    color: white;
    margin-top: 30px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 3rem;
    margin-bottom: 0.5rem;
}

.hero p {
    color: #cbd5e1;
    font-size: 1.1rem;
}

.stButton > button {
    width: 100%;
    height: 3.2rem;
    border-radius: 12px;
    font-weight: bold;
    border: none;
    background: #22c55e;
    color: white;
}

.stButton > button:hover {
    background: #16a34a;
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 40px;
    font-size: 14px;
}

.sql-card {
    padding: 10px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)



# -------------------------
# Sidebar
# -------------------------
if "query_count" not in st.session_state:
    st.session_state.query_count = 0

with st.sidebar:

    st.title("🤖 AI SQL Assistant")

    st.metric(
        "📊 Queries Generated",
        st.session_state.query_count
    )

    st.divider()

    st.markdown("### 🎯 What Can I Ask?")

    st.info("""
Ask questions in plain English.

Examples:

• Show all customers from Bangalore

• Show top 5 products by sales

• Find customers who purchased Shoes

• Show average order amount
""")

    st.divider()

    st.markdown("### 🔥 Popular Business Questions")

    st.caption("📈 Show monthly sales trend")

    st.caption("🏆 Find highest selling product")

    st.caption("💰 Calculate total revenue")

    st.caption("👥 Count total customers")

    st.caption("🛍️ Show customer purchases")

    st.caption("📊 Show average order value")

    st.divider()

    st.markdown("### 💡 Tips")

    st.success("""
✅ Ask complete questions

✅ Mention products/customers

✅ Request Top N analysis

✅ Use business language
""")

    st.divider()

    st.markdown("### 🚀 Project Highlights")

    st.write("🧠 Natural Language → SQL")

    st.write("🤖 AI-Powered Query Generation")

    st.write("📘 SQL Explanation")

    st.write("📥 Download SQL")

    st.write("⚡ Real-time Generation")

    st.divider()

    st.markdown("### 👨‍💻 About Project")

    st.markdown("""
**AI SQL Query Generator**

Generate SQL queries using plain English.

Built using:

🐍 Python

🎨 Streamlit

🌐 OpenRouter

🤖 ERNIE 5.5 Flash
""")
# -------------------------
# API Check
# -------------------------
if not api_key:
    st.error("OPENROUTER_API_KEY not found in .env file")
    st.stop()

# -------------------------
# OpenRouter Client
# -------------------------
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

# -------------------------
# Header
# -------------------------

st.markdown("""
<div class="hero">

<h1>🤖 AI SQL Query Generator</h1>
<p>
🧠 Powered by ERNIE 5.5 Flash |
🌐 OpenRouter API |
🐍 Python |
🎨 Streamlit
</p>
</div>
""", unsafe_allow_html=True)

# -------------------------
# User Input
# -------------------------
question = st.text_area(
    "Ask a question in plain English",
    placeholder="Example: Show all customers from Bangalore",
    height=150
)

# -------------------------
# Generate Button
# -------------------------
if st.button("⚡ Generate SQL"):

    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    prompt = f"""
You are an expert SQL developer.

Database Schema:

customers(
    customer_id,
    customer_name,
    city,
    email
)

orders(
    order_id,
    customer_id,
    product_name,
    amount,
    order_date
)

Convert the following question into SQL.

Question:
{question}

Rules:
- Return only SQL.
- No explanation.
- No markdown.
- No backticks.
"""

    try:

        progress_bar = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress_bar.progress(i + 1)

        with st.spinner("🤖 AI is generating SQL..."):

            completion = client.chat.completions.create(
                model="baidu/ernie-5.5-flash-preview:free",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        sql_query = completion.choices[0].message.content.strip()

        st.session_state.query_count += 1

        st.success("✅ SQL Generated Successfully!")

        # -------------------------
        # Explanation
        # -------------------------

        explanation_prompt = f"""
Explain this SQL query in simple English:

{sql_query}
"""

        with st.spinner("📖 Generating Explanation..."):

            explanation = client.chat.completions.create(
                model="baidu/ernie-5.5-flash-preview:free",
                messages=[
                    {
                        "role": "user",
                        "content": explanation_prompt
                    }
                ]
            )

        explanation_text = (
            explanation.choices[0]
            .message.content
        )

        # -------------------------
        # Output Layout
        # -------------------------

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("💻 Generated SQL")

            st.code(
                sql_query,
                language="sql"
            )

        with col2:
            st.subheader("📘 Explanation")

            st.write(explanation_text)

        st.download_button(
            label="⬇ Download SQL",
            data=sql_query,
            file_name="generated_query.sql",
            mime="text/sql"
        )

    except Exception as e:
        st.error(f"Error: {str(e)}")

# -------------------------
# User Guide & Workflow
# -------------------------

st.divider()

with st.expander("📖 How to Use This AI SQL Generator & How It Works"):

    st.markdown("""
## 🚀 How to Use

### Step 1
Enter your question in plain English.

**Examples:**

- Show all customers from Bangalore
- Show top 5 products by sales
- Show total sales by product
- Find customers who purchased Shoes

---

### Step 2
Click the **⚡ Generate SQL** button.

---

### Step 3
The AI will automatically generate:

✅ SQL Query

✅ Plain-English Explanation

✅ Downloadable SQL File

---

### Step 4
Review the generated query.

You can use the generated SQL in:

- MySQL
- PostgreSQL
- SQL Server
- SQLite
- Oracle Database

---

## ⚙️ How It Works

### 1️⃣ User Input

The user enters a business question in natural language.

Example:

> Show top 5 products by sales

⬇️

### 2️⃣ Prompt Engineering

The application combines:

- User Question
- Database Schema
- SQL Rules
- AI Instructions

into a structured prompt.

⬇️

### 3️⃣ AI Processing

The prompt is sent to:

🌐 OpenRouter API

which forwards it to:

🤖 ERNIE 5.5 Flash AI

⬇️

### 4️⃣ SQL Generation

The AI understands:

✅ User Intent

✅ Database Schema

✅ Table Relationships

✅ SQL Syntax

and creates the SQL query.

⬇️

### 5️⃣ Explanation Generation

The generated SQL is sent back to the AI.

The AI creates a human-friendly explanation.

⬇️

### 6️⃣ Result Display

The application shows:

💻 Generated SQL

📘 Query Explanation

📥 Download SQL Button

📊 Query Statistics

---

## 🏗️ Tech Stack

🐍 Python

🎨 Streamlit

🌐 OpenRouter API

🤖 ERNIE 5.5 Flash

📄 SQL

🔐 Python Dotenv

---

## 🎯 Project Purpose

This project helps users generate SQL queries using plain English without manually writing SQL syntax.

It is useful for:

- Beginners learning SQL
- Data Analysts
- BI Professionals
- Students
- AI & ML Enthusiasts
""")

# -------------------------
# Footer
# -------------------------

st.markdown("""
<hr>
<div class="footer">
Built with ❤️ using Streamlit + OpenRouter + ERNIE AI

<br><br>

🧠 Natural Language → SQL → Explanation → Download

</div>
""", unsafe_allow_html=True)