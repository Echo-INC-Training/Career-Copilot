
from src.tools.tool_registry import get_career_tools


tools = get_career_tools()

print(f"\nRegistered tools: {len(tools)}\n")

for tool in tools:
    print(f"Name: {tool.metadata.name}")
    print(f"Description: {tool.metadata.description}")
    print("-" * 60)

assert len(tools) == 5

expected_tools = {
    "parse_cv",
    "match_job",
    "analyze_skill_gaps",
    "generate_career_roadmap",
    "generate_interview_questions",
}

registered_tools = {tool.metadata.name for tool in tools}

assert registered_tools == expected_tools

print("\nAll Career Copilot tools registered successfully!")
