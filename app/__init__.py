import os
import google.auth

_, project_id = google.auth.default()
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", project_id or "life-coach-tracker")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", 'us-central1')
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")
os.environ.setdefault("STAGING_BUCKET", "gs://documentation_research")