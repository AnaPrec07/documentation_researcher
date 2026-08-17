import vertexai
from vertexai import agent_engines
import os
from vertexai.preview.reasoning_engines import AdkApp
from app.agent import root_agent
from google.adk.memory import VertexAiMemoryBankService
# Import the class we defined in our module


PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "life-coach-tracker")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", 'us-central1')
STAGING_BUCKET = os.getenv("STAGING_BUCKET", "gs://documentation_research")

# 1. Initialize Vertex AI
vertexai.init(
    project=PROJECT_ID, 
    location=LOCATION, 
    staging_bucket=STAGING_BUCKET
)

# 2. Test locally before deploying
print("Testing locally...")
adk_app = AdkApp(
    agent=root_agent,
    enable_tracing=True
)

# 3. Get requirements and extra packages
with open("./app/requirements.txt", "r") as f:
    requirements = f.read().strip().split("\n")


extra_packages_str = os.environ.get("EXTRA_PACKAGES", "./app")
extra_packages = [
    pkg.strip() for pkg in extra_packages_str.split(",") if pkg.strip()
]

# 4. Deploy to Reasoning Engine
print("Deploying to Vertex AI Reasoning Engine (This takes a few minutes)...")
reasoning_engine = agent_engines.create(
    adk_app,
    display_name="Documentation Agent",
    description="An ADK agent that researches GCP documentation.",
    requirements=requirements,
    # IMPORTANT: This packages your local 'agent' folder and uploads it!
    extra_packages=extra_packages, 
)

print(f"Deployed successfully!")
print(f"Resource name: {reasoning_engine.resource_name}")