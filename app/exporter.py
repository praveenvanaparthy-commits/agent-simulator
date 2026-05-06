import os

def export_to_txt(jira_id, test_cases):
    filename = f"{jira_id}_testcases.txt"
    
    with open(filename, "w", encoding="utf-8") as f:
        for i, tc in enumerate(test_cases, start=1):
            f.write(f"Test Case {i}\n")
            f.write(f"Title: {tc['title']}\n")
            f.write("Steps:\n")
            for step in tc["steps"]:
                f.write(f" - {step}\n")
            f.write(f"Expected Result: {tc['expected_result']}\n")
            f.write("\n" + "-"*40 + "\n\n")

    return os.path.abspath(filename)


def export_to_excel(jira_id, test_cases):
    import csv
    
    filename = f"{jira_id}_testcases.csv"  # Excel opens CSV
    
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        
        writer.writerow(["Title", "Steps", "Expected Result"])
        
        for tc in test_cases:
            steps = " | ".join(tc["steps"])
            writer.writerow([tc["title"], steps, tc["expected_result"]])

    return os.path.abspath(filename)