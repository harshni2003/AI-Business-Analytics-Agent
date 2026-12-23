# 📊 AI Business Analytics & Decision Support Agent

An AI-powered business analytics application that helps users analyze business data, monitor performance, visualize key metrics, and receive intelligent business recommendations using Generative AI.

## 🚀 Project Overview

The AI Business Analytics & Decision Support Agent is developed using Python, Streamlit, Pandas, Altair, and Groq AI.

Users can upload their business CSV files, analyze sales performance, calculate important business KPIs, visualize business trends, and interact with an AI assistant to get answers to business-related questions.

## ✨ Key Features

- **CSV Data Upload:** Upload business datasets for analysis.
- **Data Validation:** Check required columns before analysis.
- **Business KPI Dashboard:** Calculate total revenue, cost, profit, orders, and profit margin.
- **Advanced KPIs:** Calculate average order value, revenue per unit, and profit per order.
- **Interactive Visualizations:** Display revenue and profit by region, product, and sales channel.
- **Business Insights:** Identify the best-performing region and sales channel.
- **AI Business Assistant:** Ask questions about business data and receive AI-generated answers.
- **Business Report Download:** Download analyzed business data as a CSV report.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| Streamlit | Web application development |
| Altair | Data visualization |
| Groq API | Generative AI integration |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
AI-Business-Analytics-Agent/
│
├── app.py
├── ai_assistant.py
├── requirements.txt
├── .env
├── .gitignore
│
├── data/
│   └── sales_data.csv
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/harshni2003/AI-Business-Analytics-Agent.git
```

### 2. Navigate to the project folder

```bash
cd AI-Business-Analytics-Agent
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

For Git Bash:

```bash
source .venv/Scripts/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure your Groq API key

Create a `.env` file in the project directory and add your Groq API key using the environment variable name configured in `ai_assistant.py`.

Never share your API key publicly.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Business KPIs

The application calculates:

- Total Revenue
- Total Cost
- Total Profit
- Total Orders
- Profit Margin
- Average Order Value
- Revenue per Unit
- Profit per Order
- Best Performing Region

## 🤖 AI Business Assistant

The application integrates Groq AI to answer business-related questions.

**Example question:**

"Which region generates the highest profit?"

**Example AI response:**

"The East region generates the highest profit, with a total profit of $1,217,220."

The AI assistant helps users understand business performance and make data-driven decisions.

## 🎯 Project Objectives

- Simplify business data analysis.
- Automate business KPI calculations.
- Visualize business performance.
- Generate AI-powered business insights.
- Support data-driven business decisions.

## 🔮 Future Scope

- Sales forecasting.
- Customer segmentation.
- Advanced predictive analytics.
- Automated PDF business reports.
- More advanced AI recommendations.

## 👩‍💻 Author

**Harshni Rao**

GitHub: [harshni2003](https://github.com/harshni2003)

---

⭐ If you find this project useful, consider giving it a star!