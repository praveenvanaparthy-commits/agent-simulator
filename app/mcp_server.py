# app/mcp_server.py

from fastapi import FastAPI
from app.tools import generate_tc_prompt

app = FastAPI()

@app.post("/tool/generate_test_cases")
def generate_test_cases_tool(request: dict):
    jira_id = request.get("jira_id")
    
    result = generate_tc_prompt(jira_id)
    
    return {
        "content": result["prompt"]
    }