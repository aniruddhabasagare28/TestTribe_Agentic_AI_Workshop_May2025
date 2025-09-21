import re
import csv

def read_input(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def parse_bug(raw_text):
    """
    Parses raw bug logs and expands each step into a separate row.
    The bug title is only present for the first step of each defect.
    Expected, Actual, and Severity are only present for the last step.
    Handles both comma and arrow separators for steps.
    """
    bug_entries = re.split(r'-{3,}', raw_text.strip())
    bugs = []
    for entry in bug_entries:
        # Title
        title_match = re.search(r'Title[:\-]?\s*(.*)', entry)
        title = title_match.group(1).strip() if title_match else ''
        # Steps to Reproduce
        steps_match = re.search(r'Steps[:\-]?\s*(.*)', entry)
        if steps_match:
            steps = steps_match.group(1).strip()
            steps_list = re.split(r',|→', steps)
            steps_list = [s.strip() for s in steps_list if s.strip()]
        else:
            steps_list = ['']
        # Expected
        expected_match = re.search(r'Expected[:\-]?\s*(.*)', entry)
        expected = expected_match.group(1).strip() if expected_match else ''
        # Actual
        actual_match = re.search(r'Actual[:\-]?\s*(.*)', entry)
        actual = actual_match.group(1).strip() if actual_match else ''
        # Severity
        severity_match = re.search(r'Severity[:\-]?\s*(.*)', entry)
        severity = severity_match.group(1).strip().upper() if severity_match else ''
        # For each step, create a separate row; title only for first step
        for i, step in enumerate(steps_list):
            bugs.append({
                'Bug ID / Title': title if i == 0 else '',
                'Steps to Reproduce': step,
                'Expected behavior': expected if i == len(steps_list) - 1 else '',
                'Actual behavior': actual if i == len(steps_list) - 1 else '',
                'Severity': severity if i == len(steps_list) - 1 else ''
            })
    return bugs

def summarize_bug(bugs):
    """
    Cleans and structures bug data.
    """
    cleaned_bugs = []
    for bug in bugs:
        cleaned_bug = {}
        cleaned_bug['Bug ID / Title'] = bug.get('Bug ID / Title', '').strip()
        cleaned_bug['Steps to Reproduce'] = bug.get('Steps to Reproduce', '').strip()
        cleaned_bug['Expected behavior'] = bug.get('Expected behavior', '').strip()
        cleaned_bug['Actual behavior'] = bug.get('Actual behavior', '').strip()
        severity = bug.get('Severity', '').strip().upper()
        cleaned_bug['Severity'] = severity
        cleaned_bugs.append(cleaned_bug)
    return cleaned_bugs

def save_csv(bug_list, output_file):
    if not bug_list:
        print("No bugs found to save.")
        return
    keys = ['Bug ID / Title', 'Steps to Reproduce', 'Expected behavior', 'Actual behavior', 'Severity']
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for bug in bug_list:
            writer.writerow({
                'Bug ID / Title': bug.get('Bug ID / Title', ''),
                'Steps to Reproduce': bug.get('Steps to Reproduce', ''),
                'Expected behavior': bug.get('Expected behavior', ''),
                'Actual behavior': bug.get('Actual behavior', ''),
                'Severity': bug.get('Severity', '')
            })