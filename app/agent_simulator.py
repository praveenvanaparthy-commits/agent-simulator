import requests
import json
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MCP_TOOL_URL = "http://127.0.0.1:9001/tool/generate_test_cases"


def call_mcp_tool(jira_id):
    response = requests.post(
        MCP_TOOL_URL,
        json={"jira_id": jira_id}
    )
    return response.json()["content"]


def call_real_llm(prompt):
    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role": "system", "content": "You are a QA expert."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        return [{"error": content}]


def run_agent(jira_id):
    # ✅ everything INSIDE function only
    print(f"\n🔹 Fetching prompt from MCP tool for {jira_id}...\n")

    prompt = call_mcp_tool(jira_id)

    print("🔹 Prompt sent to LLM:\n")
    print(prompt[:500])

    print("\n🔹 Generating test cases using LLM...\n")

    test_cases = call_real_llm(prompt)

    print("✅ Generated Test Cases:\n")
    print(json.dumps(test_cases, indent=2))

    return {
        "jira_id": jira_id,
        "prompt": prompt,
        "test_cases": test_cases
    }


if __name__ == "__main__":
    run_agent("JIRA-101")