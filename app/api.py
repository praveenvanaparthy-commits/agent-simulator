from fastapi import FastAPI
from pydantic import BaseModel
from app.agent_simulator import run_agent

app = FastAPI()


class JiraRequest(BaseModel):
    jira_id: str


@app.get("/")
def home():
    return {"status": "QA Agent API running"}


@app.post("/generate-testcases")
def generate(req: JiraRequest):
    return run_agent(req.jira_id)