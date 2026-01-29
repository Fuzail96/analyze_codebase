import os
import subprocess
import tempfile

def prepare_codebase(source: str) -> str:
    """
    Normalize codebase source.
    Supports:
    - Local filesystem path
    - GitHub repository URL
    Returns a local directory path.
    """
    if source.startswith("http"):
        tmp_dir = tempfile.mkdtemp(prefix="codebase_")
        subprocess.run(
            ["git", "clone", "--depth=1", source, tmp_dir],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return tmp_dir

    if not os.path.isdir(source):
        raise ValueError(f"Invalid codebase source: {source}")

    return source
