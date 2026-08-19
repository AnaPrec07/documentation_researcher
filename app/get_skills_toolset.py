from google.adk.skills import load_skill_from_dir
import pathlib
from google.adk.tools.skill_toolset import SkillToolset
from app.mcp_client import dev_knowledge_toolset

def get_skills_toolset():
    list_of_skills = [
    ]
    for skill_name in [
        "google-cloud-solution-architecture",
        "google-cloud-waf-operational-excellence",
        "google-cloud-waf-cost-optimization",
        "google-cloud-waf-operational-excellence",
        "google-cloud-waf-performance-optimization",
        "google-cloud-waf-reliability",
        "google-cloud-waf-security",
        "gemini-api",
        "c4-architecture"
    ]:
        list_of_skills.append(load_skill_from_dir(
            pathlib.Path(__file__).parent / "skills" / skill_name
        ))


    skills_toolset = SkillToolset(
        skills=list_of_skills,
        additional_tools=[dev_knowledge_toolset]
    )
    return skills_toolset