import os
from pathlib import Path
from typing import List

from pydantic_ai import RunContext
from pydantic_ai.toolsets import FunctionToolset

from agents.qa_agent import qa_agent

import dotenv

dotenv.load_dotenv()


def get_base_dir() -> Path:
    return Path(os.environ.get("BASE_DIR", "data")).resolve()


def _safe_path(filename: str) -> Path:
    path = (get_base_dir() / filename).resolve()
    return path


file_manager_toolset = FunctionToolset()


@file_manager_toolset.tool
def list_files(ctx: RunContext) -> List[str]:
    """List all files in the base directory."""
    return [f.name for f in get_base_dir().iterdir() if f.is_file()]


@file_manager_toolset.tool
def read_file(ctx: RunContext, filename: str) -> str:
    """Return the contents of a file."""
    path = _safe_path(filename)
    return path.read_text()


@file_manager_toolset.tool
def write_file(ctx: RunContext, filename: str, content: str, mode: str = "w") -> str:
    """
    Write to a file with the given mode.
    Modes: 'w' = overwrite, 'a' = append
    """
    path = _safe_path(filename)
    with open(path, mode) as f:
        f.write(content)
    return f"File '{filename}' written in mode '{mode}'."


@file_manager_toolset.tool
def delete_file(ctx: RunContext, filename: str) -> str:
    """Delete a file by filename."""
    path = _safe_path(filename)
    path.unlink()
    return f"File '{filename}' deleted."


@file_manager_toolset.tool
def answer_question_about_files(ctx: RunContext, query: str) -> str:
    """
    Answer high-level questions about file contents (e.g., what is this repo about?).
    This is a stub and needs planning logic / synthesis later.
    """
    # 1. List all files
    file_names = list_files(ctx)
    if not file_names:
        return "No files found in the directory."

    # 2. Read contents
    contents = []
    for name in file_names:
        try:
            content = read_file(ctx, name)
            contents.append(f"### {name}\n{content}")
        except Exception as e:
            contents.append(f"### {name}\n[Error reading file: {e}]")

    # 3. Combine content
    combined = "\n\n".join(contents)

    # 4. Use sub-agent to analyze it
    sub_agent = qa_agent

    full_prompt = (
        f"The user asked: {query}\n\nHere are the files contents:\n\n{combined}"
    )
    result = sub_agent.run_sync(full_prompt)

    return result.output
