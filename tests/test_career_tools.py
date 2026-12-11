
from src.tools.career_tools import (
    match_job,
    analyze_skill_gaps,
    generate_career_roadmap,
    generate_interview_questions,
)

candidate_profile = {
    "name": "Youssef Ebrahim",
    "education": [
        "BSc Artificial Intelligence and Data Science"
    ],
    "experience": [
        "Machine Learning Engineer Intern at DEPI"
    ],
    "projects": [
        "Smart Sign - ASL Recognition",
        "Rafiq - RAG Chatbot"
    ],
    "skills": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "LangChain",
        "RAG",
        "FastAPI"
    ],
    "certifications": [
        "Machine Learning Specialization"
    ]
}

job_description = """
Machine Learning Engineer

Requirements:
- Strong Python programming.
- Machine Learning and Deep Learning.
- Experience with NLP and LLMs.
- Knowledge of PyTorch.
- Experience with REST APIs and FastAPI.
- Knowledge of Docker and model deployment.
- Understanding of model evaluation.
"""


if __name__ == "__main__":

    print("\n========== 1. JOB MATCHING ==========")

    match_result = match_job(
        candidate_profile,
        job_description
    )

    print(match_result)

    assert 0 <= match_result["match_score"] <= 100
    assert isinstance(match_result["matching_skills"], list)
    assert isinstance(match_result["missing_skills"], list)

    print("\nJob matching passed!")

    print("\n========== 2. SKILL GAP ANALYSIS ==========")

    gap_result = analyze_skill_gaps(
        candidate_profile,
        job_description
    )

    print(gap_result)

    assert isinstance(gap_result["skill_gaps"], list)
    assert isinstance(gap_result["priority_levels"], dict)
    assert isinstance(gap_result["gap_explanations"], dict)

    print("\nSkill gap analysis passed!")

    print("\n========== 3. CAREER ROADMAP ==========")

    roadmap_result = generate_career_roadmap(
        target_role="Machine Learning Engineer",
        current_skills=candidate_profile["skills"],
        skill_gaps=gap_result["skill_gaps"]
    )

    print(roadmap_result)

    assert isinstance(roadmap_result["roadmap"], list)

    print("\nCareer roadmap passed!")

    print("\n========== 4. INTERVIEW QUESTIONS ==========")

    interview_result = generate_interview_questions(
        target_role="Machine Learning Engineer",
        experience_level="Entry Level",
        candidate_skills=candidate_profile["skills"]
    )

    print(interview_result)

    assert isinstance(interview_result["technical_questions"], list)
    assert isinstance(interview_result["behavioral_questions"], list)
    assert isinstance(interview_result["scenario_questions"], list)

    print("\nInterview questions passed!")

    print("\nAll four Career Tools passed!")
