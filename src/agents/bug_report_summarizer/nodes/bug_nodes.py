import re
import csv

def read_input(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def parse_bug(raw_text):
    """
    Parses raw bug logs. Assumes each bug starts with 'Bug ID:' or 'Title:' and uses blank lines to separate bugs.
    Adjust regex as per your actual log format.
    """
    bug_entries = re.split(r'\n\s*\n', raw_text.strip())
    bugs = []
    for entry in bug_entries:
        bug = {}
        # Extract Bug ID or Title
        id_match = re.search(r'Bug ID[:\-]?\s*(.*)', entry)
        title_match = re.search(r'Title[:\-]?\s*(.*)', entry)
        bug['Bug ID / Title'] = (id_match.group(1) if id_match else (title_match.group(1) if title_match else ''))
        # Steps to Reproduce
        steps_match = re.search(r'Steps to Reproduce[:\-]?\s*(.*?)(?:Expected|Actual|Severity|$)', entry, re.DOTALL)
        bug['Steps to Reproduce'] = steps_match.group(1).strip() if steps_match else ''
        # Expected vs Actual
        expected_match = re.search(r'Expected[:\-]?\s*(.*)', entry)
        actual_match = re.search(r'Actual[:\-]?\s*(.*)', entry)
        bug['Expected behavior'] = expected_match.group(1).strip() if expected_match else ''
        bug['Actual behavior'] = actual_match.group(1).strip() if actual_match else ''
        # Severity
        severity_match = re.search(r'Severity[:\-]?\s*(.*)', entry)
        bug['Severity'] = severity_match.group(1).strip() if severity_match else ''
        bugs.append(bug)
    return bugs

def summarize_bug(bugs):
    """
    Cleans and structures bug data. Here, just returns the parsed bugs.
    """
    return bugs

def save_csv(bug_list, output_file):
    if not bug_list:
        print("No bugs found to save.")
        return
    keys = ['Bug ID / Title', 'Steps to Reproduce', 'Expected behavior', 'Actual behavior', 'Severity']
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for bug in bug_list:
            writer.writerow(bug)