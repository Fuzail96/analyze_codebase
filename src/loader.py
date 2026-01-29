import os
from config import SUPPORTED_EXTENSIONS

def load_codebase(path: str) -> dict[str, str]: 
    files_text = {}
    for root, _, files in os.walk(path):
        for file in files:
            ext = os.path.splitext(file)[1]
            if ext in SUPPORTED_EXTENSIONS:
                file_path = os.path.join(root, file)
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    files_text[file_path] = f.read()
    return files_text
