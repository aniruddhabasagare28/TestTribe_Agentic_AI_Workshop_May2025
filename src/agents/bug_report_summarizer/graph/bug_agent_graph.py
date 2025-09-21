from nodes.bug_nodes import read_input, parse_bug, summarize_bug, save_csv
from state.bug_agent_state import AgentState

def run_agent(input_file, output_file):
    state = AgentState()
    state.raw_text = read_input(input_file)
    state.parsed_bugs = parse_bug(state.raw_text)
    state.summary = summarize_bug(state.parsed_bugs)
    save_csv(state.summary, output_file)
    print(f"Saved summary to {output_file}")