def get_jira_story(jira_id: str):
    return {
        "summary": f"Story for {jira_id}",
        "description": "User should be able to login",
        "acceptance_criteria": """
        - User enters valid credentials
        - System should authenticate user
        - Error shown for invalid login
        """
    }


def parse_jira(jira_id: str):
    jira_data = get_jira_story(jira_id)
    return jira_data