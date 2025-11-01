import os
import tomlkit

# Path to the repo root
repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))

# Load pyproject.toml
pyproject_file = os.path.join(repo_root, "pyproject.toml")
with open(pyproject_file, "r", encoding="utf-8") as f:
    pyproject_data = tomlkit.load(f)
    version = pyproject_data["project"]["version"]

# Path to version.py
version_file = os.path.join(repo_root, "pyjamas", "version.py")
with open(version_file, "w", encoding="utf-8") as f:
    f.write(f'__version__ = "{version}"\n')
