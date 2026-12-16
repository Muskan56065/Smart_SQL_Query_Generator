
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def generate_sql(question):

    prompt = f"""
You are an expert MySQL 8 SQL developer.

USER REQUEST:
{question}

YOUR TASK:
Generate the SQL query requested by the user.

RULES:
1. Support all SQL operations:
   SELECT, INSERT, UPDATE, DELETE,
   CREATE, ALTER, DROP and TRUNCATE.
2. Support JOINs, CTEs, subqueries,
   window functions and aggregate functions.
3. Support GROUP BY, HAVING, UNION and CASE.
4. Use the table and column names provided by the user.
5. Do not restrict queries to predefined tables.
6. If table or column names are missing,
   make reasonable assumptions and list them as SQL comments.
7. Use MySQL 8 syntax.
8. Return the complete SQL query.
9. Do not execute the query.
10. Do not refuse a query simply because its table
    or column names are not predefined.
11. Return SQL only, without Markdown code fences.

Generate the requested SQL now.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0,
            "num_predict": 1024
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["response"].strip()
