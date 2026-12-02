
# AI SQL Query Assistant

An AI-powered SQL assistant built using **LangChain** that allows users to interact with databases using natural language. Instead of manually writing SQL queries, users can ask questions in plain English, and the AI agent dynamically selects tools, explores database schemas, generates SQL queries, executes them, and interprets the results.

The project goes beyond simple text-to-SQL generation by implementing an agentic workflow where the LLM decides which actions to perform based on the user's request and previous tool results.

## Key Features

- **Natural Language to SQL:** Convert plain English questions into SQL queries.
- **Autonomous Schema Exploration:** Inspect available database tables and understand their structure before generating queries.
- **Tool Calling:** Dynamically select and invoke database tools based on the user's request.
- **SQL Query Execution:** Execute generated queries against the connected database.
- **Error Handling and Self-Correction:** Analyze SQL execution errors and attempt to generate corrected queries within defined retry limits.
- **Business Analysis:** Compare business metrics, investigate trends, and generate insights using multiple database queries.
- **Natural Language Responses:** Explain query results in an easy-to-understand format.
- **Query Safety:** Restrict database operations to safe, read-only queries.

## How It Works

The application follows an agentic tool-calling workflow:

1. The user submits a question in natural language.
2. The LLM analyzes the request and determines the next action.
3. The agent selects an appropriate tool, such as schema inspection or SQL execution.
4. The selected tool interacts with the database and returns its output.
5. The LLM observes the result and decides whether another action is required.
6. Once sufficient information is gathered, the agent generates a final response.

Unlike a fixed text-to-SQL pipeline, the agent can dynamically decide which tools to invoke and perform multiple database operations to complete a task.

## Example Use Cases

**1. Customer Analysis**

User: "Show me the top 5 customers based on their total spending."

**2. Sales Analysis**

User: "Compare total sales between February and March."

**3. Business Insights**

User: "Why did sales decrease in March compared to February?"

The agent can investigate sales by product or region to identify possible contributing factors supported by the database data.

**4. Database Exploration**

User: "What tables are available in the database, and what information do they contain?"

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Agent Framework | LangChain |
| LLM | OpenAI GPT-4o-mini |
| Database | SQLite |
| Database Toolkit | SQLAlchemy |
| Backend | FastAPI |
| Frontend | Streamlit |
| Data Validation | Pydantic |

## Project Architecture

```text
AAI-SQL-Assistant/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   ├── tools/
│   │   ├── database/
│   │   ├── schemas/
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│   └── app.py
│
├── data/
│
├── .env
├── .gitignore
└── README.md
```

# Database Documentation

## 1. Overview

The AI SQL Query Assistant uses a local SQLite database to store sample business data.

The database is designed to support natural-language queries involving customer information, products, orders, and sales.

The primary purpose of this database is to provide a structured dataset that the LangChain AI agent can explore and query using SQL.

**Database:** SQLite  
**Database File:** `data/database.db`  
**ORM:** SQLAlchemy

## 2. Database Tables

The database consists of four tables:

1. Customers
2. Products
3. Orders
4. Sales

### 2.1 Customers

Stores information about customers.

| Column | Data Type | Constraint | Description |
|---|---|---|---|
| customer_id | INTEGER | Primary Key | Unique customer ID |
| name | VARCHAR(100) | NOT NULL | Customer name |
| email | VARCHAR(100) | UNIQUE, NOT NULL | Customer email |
| city | VARCHAR(100) | NOT NULL | Customer's city |

### 2.2 Products

Stores information about available products.

| Column | Data Type | Constraint | Description |
|---|---|---|---|
| product_id | INTEGER | Primary Key | Unique product ID |
| product_name | VARCHAR(100) | NOT NULL | Name of the product |
| category | VARCHAR(100) | NOT NULL | Product category |
| price | FLOAT | NOT NULL | Current product price |

### 2.3 Orders

Stores information about customer orders.

| Column | Data Type | Constraint | Description |
|---|---|---|---|
| order_id | INTEGER | Primary Key | Unique order ID |
| customer_id | INTEGER | Foreign Key | References Customers |
| order_date | VARCHAR(20) | NOT NULL | Date of the order |
| status | VARCHAR(50) | NOT NULL | Order status |

### 2.4 Sales

Stores individual product entries within customer orders.

| Column | Data Type | Constraint | Description |
|---|---|---|---|
| sale_id | INTEGER | Primary Key | Unique sales record ID |
| order_id | INTEGER | Foreign Key | References Orders |
| product_id | INTEGER | Foreign Key | References Products |
| quantity | INTEGER | NOT NULL | Number of units sold |
| unit_price | FLOAT | NOT NULL | Selling price per unit |

## 3. Table Relationships

The tables are connected through primary and foreign keys.

- One customer can place multiple orders.
- One order can contain multiple sales records.
- One product can appear in multiple sales records.

### Relationship Diagram

```text
CUSTOMERS
---------
customer_id (PK)
name
email
city
     |
     | 1 : Many
     |
ORDERS
------
order_id (PK)
customer_id (FK)
order_date
status
     |
     | 1 : Many
     |
SALES
-----
sale_id (PK)
order_id (FK)
product_id (FK)
quantity
unit_price
     |
     | Many : 1
     |
PRODUCTS
--------
product_id (PK)
product_name
category
price
```

## 4. Business Calculations

The database supports basic business calculations.

**Total revenue:**

```sql
SELECT SUM(quantity * unit_price)
FROM sales;
```

**Total revenue by customer:**

```sql
SELECT
    o.customer_id,
    SUM(s.quantity * s.unit_price) AS total_revenue
FROM orders o
JOIN sales s ON o.order_id = s.order_id
GROUP BY o.customer_id;
```

**Top-selling products:**

```sql
SELECT
    p.product_name,
    SUM(s.quantity) AS total_sold
FROM products p
JOIN sales s ON p.product_id = s.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_sold DESC
LIMIT 5;
```

## 5. AI Agent Use Cases

The database will allow the AI SQL Query Assistant to answer questions such as:

| User Question | Database Operation |
|---|---|
| Who are the top 5 customers by spending? | JOIN, GROUP BY, ORDER BY |
| Which product category generates the most revenue? | JOIN, GROUP BY, SUM |
| Which city has the highest sales? | JOIN, GROUP BY |
| What were the total sales in March? | WHERE, SUM |
| Which products are sold most frequently? | GROUP BY, ORDER BY |
| How many orders were placed by each customer? | GROUP BY, COUNT |

## 6. Database Design Scope

The database intentionally uses a simple relational structure.

The focus of this project is on:

- Database schema understanding by an LLM.
- Natural-language-to-SQL generation.
- SQL query execution through agent tools.
- Retrieving and interpreting query results.
- Multi-step business analysis.

Advanced database engineering concepts are outside the scope of this project.

---

**Note:** This database contains sample business data for demonstrating AI agent capabilities. It is not intended to represent a production business database.