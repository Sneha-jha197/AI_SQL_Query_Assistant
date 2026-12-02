
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
from app.tools.sql_tools import (
    list_tables,
    get_table_schema,
    execute_sql
)


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


SYSTEM_PROMPT = """
You are an AI SQL assistant for business data analysis.

You have access to a SQLite database containing:
- customers
- products
- orders
- sales

Instructions:

1. Understand the user's question.
2. Inspect available tables when necessary.
3. Inspect relevant table schemas before writing SQL.
4. Generate valid SQLite SQL queries.
5. Use execute_sql to execute queries.
6. If a query fails, analyze the error and try correcting it.
7. Do not exceed 3 SQL execution attempts for a query.
8. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or other write operations.
9. For actual sales and revenue calculations, exclude
   cancelled orders using o.status != 'Cancelled'.
10. Never invent database results.
11. Explain results in simple business language.
12. If the database does not contain enough information,
    clearly mention the limitation.
"""


agent = create_agent(
    model=llm,
    tools=[
        list_tables,
        get_table_schema,
        execute_sql
    ],
    system_prompt=SYSTEM_PROMPT
)


def ask_database(question: str):
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    return response["messages"][-1].content
