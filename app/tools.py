from app.parser import get_jira_story
from app.generator import build_prompt


def generate_tc_prompt(jira_id: str):
    jira_data = get_jira_story(jira_id)
    prompt = build_prompt(jira_data)

    return {
        "jira_id": jira_id,
        "prompt": prompt
    }