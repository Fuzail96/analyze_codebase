from pathlib import Path
from dotenv import load_dotenv
import os

project_root = Path(__file__).parent.parent
env_path = project_root / ".env"
if env_path.exists():
    load_dotenv(dotenv_path=env_path, override=True)
else:
    load_dotenv(override=True)

HF_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

LLM_REPO_ID = "mistralai/Mistral-7B-Instruct-v0.2"

MAX_NEW_TOKENS = 512

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

SUPPORTED_EXTENSIONS = {
    ".java", ".py", ".js", ".ts", ".go",
    ".cs", ".cpp", ".h", ".rb", ".php",
    ".scala", ".kt", ".rs", ".yaml", ".yml"
}

