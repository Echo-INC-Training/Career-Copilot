"""
Tool registry for the Career Copilot.
"""
from llama_index.core.tools import FunctionTool

from src.tools.career_tools import (
    parse_cv,
    match_job,
    analyze_skill_gaps,
    generate_career_roadmap,
    generate_interview_questions,
)


def get_career_tools() -> list[FunctionTool]:
    """Register and return all Career Copilot tools."""

    tools = [
        FunctionTool.from_defaults(
            fn=parse_cv,
            name="parse_cv",
            description=(
                "Extract candidate information from raw CV text. "
                "Returns name, education, experience, projects, "
                "skills, and certifications."
            ),
        ),

        FunctionTool.from_defaults(
            fn=match_job,
            name="match_job",
            description=(
                "Compare a candidate profile against a job description. "
                "Returns an estimated match score, matching skills, "
                "missing skills, and explanation."
            ),
        ),

        FunctionTool.from_defaults(
            fn=analyze_skill_gaps,
            name="analyze_skill_gaps",
            description=(
                "Identify missing or insufficient skills by comparing "
                "a candidate profile with a job description. "
                "Returns skill gaps, priority levels, and explanations."
            ),
        ),

        FunctionTool.from_defaults(
            fn=generate_career_roadmap,
            name="generate_career_roadmap",
            description=(
                "Generate a practical learning roadmap based on the "
                "target role, current skills, and identified skill gaps."
            ),
        ),

        FunctionTool.from_defaults(
            fn=generate_interview_questions,
            name="generate_interview_questions",
            description=(
                "Generate technical, behavioral, and scenario-based "
                "interview questions for a target role and experience level."
            ),
        ),
    ]

    return tools
