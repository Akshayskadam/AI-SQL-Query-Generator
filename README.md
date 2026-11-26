# 🤖 AI SQL Query Generator

Transform natural language into SQL queries using Generative AI.

This project allows users to generate SQL queries by simply describing their requirements in plain English. The application leverages OpenRouter and ERNIE 5.5 Flash to understand user intent, generate SQL statements, and provide easy-to-understand explanations.

---

## 🚀 Project Overview

Writing SQL queries can be challenging for beginners, business users, and analysts who may not remember database syntax.

This application bridges that gap by allowing users to type natural language questions such as:

> Show top 5 products by sales

and instantly receive:

✅ SQL Query

✅ SQL Explanation

✅ Downloadable SQL File

The project demonstrates the practical application of Generative AI, Prompt Engineering, and Streamlit in solving real-world database querying tasks.

---

## ✨ Features

### 🧠 Natural Language to SQL

Convert plain English questions into valid SQL queries.

### ⚡ AI-Powered Query Generation

Uses ERNIE 5.5 Flash through OpenRouter for intelligent query creation.

### 📘 SQL Explanation

Automatically generates easy-to-understand explanations of generated queries.

### 📥 Download SQL

Download generated queries as `.sql` files.

### 🎨 Interactive UI

Modern Streamlit interface with a clean and responsive design.

### 📊 Query Analytics

Track generated queries during a session.

---

## 🏗️ System Architecture

```text
👤 User
   │
   ▼
🎨 Streamlit UI
   │
   ▼
🧠 Prompt Engineering Layer
   │
   ▼
🌐 OpenRouter API
   │
   ▼
🤖 ERNIE 5.5 Flash AI
   │
 ┌─┴─────────────┐
 ▼               ▼
SQL Query    Explanation
   │
   ▼
📥 Download SQL
```

---

## ⚙️ Workflow

```text
User Question
      │
      ▼
Prompt Construction
      │
      ▼
OpenRouter API
      │
      ▼
ERNIE 5.5 Flash
      │
      ▼
SQL Generation
      │
      ▼
Explanation Generation
      │
      ▼
Display Result
      │
      ▼
Download SQL
```

---
## 🖼️ Application Screenshots

### 🏠 Home Page

The main interface where users can enter natural language questions and generate SQL queries using AI.

<img width="2329" height="1078" alt="Home Page" src="https://github.com/user-attachments/assets/58ada14e-4c62-4f34-a511-eb9342f7829e" />

---

### 💻 Generated SQL Output

The AI converts plain English questions into valid SQL queries in real time.

<img width="1881" height="882" alt="Generated SQL Query" src="https://github.com/user-attachments/assets/bc10cb1b-9a2e-4490-b89b-79523b983006" />

<br>

<img width="2114" height="1022" alt="Generated SQL Output Example" src="https://github.com/user-attachments/assets/bb333e1e-8ccf-4373-810d-50d367f85647" />

---

### 📘 AI SQL Explanation

The application automatically generates a human-readable explanation for every generated SQL query, helping users understand the query logic.

<img width="2114" height="1022" alt="SQL Explanation" src="https://github.com/user-attachments/assets/8aca0b43-da92-4802-99d8-13c1cf928077" />

---

### Project Workflow

Add Screenshot Here

```text
screenshots/workflow.png
```

---

## 🧠 Example Queries

### Customer Analysis

```text
Show all customers from Bangalore
```

### Sales Analysis

```text
Show top 5 products by sales
```

### Revenue Analysis

```text
Show total sales by product
```

### Product Analysis

```text
Find customers who purchased Shoes
```

### Customer Spending

```text
Show customer names and their total spending
```

---

## 🛠️ Tech Stack

### Frontend

- Streamlit

### Backend

- Python

### AI Layer

- OpenRouter API
- ERNIE 5.5 Flash

### Configuration

- Python Dotenv

### Query Generation

- Prompt Engineering

---

## 📁 Project Structure

```text
AI-SQL-Query-Generator/
│
├── app.py
├── README.md
├── requirements.txt
├── database_schema.txt
├── .gitignore
└── screenshots/
```

---

## 🔧 Installation

### Clone Repository

```bash
git clone https://github.com/Akshayskadam/AI-SQL-Query-Generator.git
```

### Move Into Project Directory

```bash
cd AI-SQL-Query-Generator
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

---

## 🎯 Use Cases

- SQL Learning
- Database Education
- Data Analytics
- BI Reporting
- Query Prototyping
- AI Demonstrations
- Prompt Engineering Projects

---

## 🚀 Future Enhancements

- CSV Upload Support
- Automatic Schema Detection
- SQL Query Execution
- Query History Management
- Interactive Data Visualisations
- Multi-Database Support
- Chat-Based SQL Assistant

---

## 👨‍💻 Author

**Akshay S Kadam**

- MCA Graduate
- Data Analyst
- AI & ML Enthusiast
- Generative AI Developer

---

## ⭐ Support

If you found this project useful, consider giving it a star on GitHub.
