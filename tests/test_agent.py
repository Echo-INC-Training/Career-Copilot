
"""
Test all five Career Copilot tools through the agent.
"""
import asyncio

from src.agent import create_career_agent


async def main():
    agent = create_career_agent()

    sample_cv = """
    Name: Ahmed Ali

    Education:
    BSc Computer Science.

    Experience:
    Machine Learning Intern.

    Projects:
    - Built a machine learning classification model.
    - Developed a basic NLP chatbot.

    Skills:
    Python, Machine Learning, NLP, SQL.

    Certifications:
    Machine Learning Specialization.
    """

    job_description = """
    Junior Machine Learning Engineer

    Requirements:
    - Strong Python programming skills.
    - Understanding of Machine Learning algorithms.
    - Experience with data preprocessing and model evaluation.
    - Knowledge of Deep Learning and PyTorch.
    - Familiarity with NLP.
    - Experience with SQL.
    - Basic knowledge of FastAPI and Docker.
    """

    response = await agent.run(
        user_msg=f"""
        Perform a complete career assessment for this candidate.

        1. Extract the candidate profile from the CV.
        2. Match the candidate against the target job.
        3. Analyze the candidate's skill gaps.
        4. Generate a practical career roadmap using the
           candidate's current skills and identified skill gaps.
        5. Generate technical, behavioral, and scenario-based
           interview questions for this target role.

        The candidate is applying for a Junior Machine Learning
        Engineer role. Based on the CV, treat the candidate as
        entry-level.

        CV:
        {sample_cv}

        Job Description:
        {job_description}
        """
    )

    print("\n========== CAREER COPILOT RESPONSE ==========\n")
    print(str(response))

    print("\n========== EXECUTED TOOLS ==========\n")

    called_tools = []

    for tool_call in response.tool_calls:
        print(f"Tool Name: {tool_call.tool_name}")
        print(f"Arguments: {tool_call.tool_kwargs}")
        called_tools.append(tool_call.tool_name)

    print("\n========== FINAL TOOL CHECK ==========\n")

    expected_tools = [
        "parse_cv",
        "match_job",
        "analyze_skill_gaps",
        "generate_career_roadmap",
        "generate_interview_questions",
    ]

    for tool in expected_tools:
        if tool in called_tools:
            print(f"SUCCESS: {tool} executed.")
        else:
            print(f"MISSING: {tool} was not executed.")

    assert all(tool in called_tools for tool in expected_tools), (
        "Some required tools were not executed."
    )

    print("\nSUCCESS: All five Career Copilot tools were executed!")


if __name__ == "__main__":
    asyncio.run(main())
