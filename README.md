# Career Copilot — Echo INC. Milestone 2.1

An LLM-powered career assistant designed to help students and fresh graduates understand their professional profile, evaluate their fit for a target role, identify skill gaps, build a learning roadmap, and prepare for interviews.

## Overview

Career Copilot uses **Groq's GPT-OSS 120B** through **LlamaIndex**. A single tool-calling agent coordinates five focused career-assistance tools and combines their outputs into a structured assessment.

## Features

- **CV parsing:** Extracts candidate information from raw CV text, including education, experience, projects, skills, and certifications.
- **Job matching:** Compares a candidate profile with a job description and returns an estimated match score, matching skills, missing skills, and an explanation.
- **Skill-gap analysis:** Identifies missing or insufficient skills, assigns priority levels, and explains why each gap matters.
- **Career roadmap generation:** Produces a phased learning roadmap with skills to learn, recommended activities, and expected outcomes.
- **Interview-question generation:** Creates technical, behavioral, and scenario-based questions tailored to the target role, experience level, and candidate skills.

## Agent Workflow

For a complete career assessment, the agent can coordinate the following sequence:

1. `parse_cv` — extract a structured candidate profile.
2. `match_job` — evaluate the candidate against the target job.
3. `analyze_skill_gaps` — identify and prioritize missing skills.
4. `generate_career_roadmap` — turn the identified gaps into a learning plan.
5. `generate_interview_questions` — prepare role- and experience-level-specific interview questions.

The agent selects tools according to the user's request. It does not need to run the complete workflow for requests that only require an individual capability.

## Available Tools

| Tool | Main inputs | Main output |
| --- | --- | --- |
| `parse_cv` | `cv_text` | Structured candidate profile |
| `match_job` | `candidate_profile`, `job_description` | Match score, matching skills, missing skills, explanation |
| `analyze_skill_gaps` | `candidate_profile`, `job_description` | Skill gaps, priority levels, explanations |
| `generate_career_roadmap` | `target_role`, `current_skills`, `skill_gaps` | Phased roadmap with activities and expected outcomes |
| `generate_interview_questions` | `target_role`, `experience_level`, `candidate_skills` | Technical, behavioral, and scenario questions |

## Technology Stack

- **Python**
- **Groq API**
- **GPT-OSS 120B**
- **LlamaIndex** — LLM integration and function-tool agent
- **Pydantic** — structured data validation
- **python-dotenv** — environment-variable loading

## Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Career-Copilot
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=openai/gpt-oss-120b
```

Replace `your_groq_api_key` with your own Groq API key.

**Important:** Keep `.env` out of version control. Never commit API keys or other secrets.

## Running the Tests

Run the project checks from the repository root with the virtual environment activated:

```bash
python -m tests.test_llm
python -m tests.test_career_tools
python -m tests.test_tool_registry
python -m tests.test_agent
```

The agent integration test checks that the complete assessment can execute all five tools and verifies the tool calls and their arguments.

## Validation

The completed integration test confirmed execution of all five registered tools:

- `parse_cv`
- `match_job`
- `analyze_skill_gaps`
- `generate_career_roadmap`
- `generate_interview_questions`

The test output reported: **“SUCCESS: All five Career Copilot tools were executed!”**

## Reliability Notes

- Job-match scores are estimates based on the supplied candidate profile and job description; they are not guarantees of employment.
- Recommendations depend on the information provided. Missing CV details should not be treated as proven experience or skills.
- Generated interview questions are practice material and are not guaranteed to appear in an actual interview.
- Do not include confidential information in CVs or other input unless you are authorized to share it with the configured LLM provider.

## Project Scope

This repository implements the Career Copilot case study for **Echo INC. — Milestone 2.1**: a single-agent career assistant with five integrated tools. It focuses on CV analysis, job matching, skill-gap analysis, career-roadmap generation, and interview preparation.

---

**Echo INC. | Milestone 2.1 — Career Copilot** """
