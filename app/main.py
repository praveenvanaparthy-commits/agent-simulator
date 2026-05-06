from fastapi import FastAPI
from app.tools import generate_tc_prompt

app = FastAPI()

@app.get("/generate")
def generate(jira_id: str):
    return generate_tc_prompt(jira_id)