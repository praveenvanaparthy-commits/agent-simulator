def build_prompt(data):
    summary = data.get("summary", "")
    description = data.get("description", "")
    acceptance = data.get("acceptance_criteria", "")

    prompt = f"""
You are a QA expert.

Generate detailed test cases for the following Jira story.

Summary:
{summary}

Description:
{description}

Acceptance Criteria:
{acceptance}

Rules:
- Understand context deeply
- Create meaningful scenarios
- Include edge cases
- Avoid generic test cases
- Output in JSON format:
[
  {{
    "title": "",
    "steps": [],
    "expected_result": ""
  }}
]
"""
    return prompt