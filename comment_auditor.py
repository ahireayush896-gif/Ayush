# this is a bot testing
"""
Comment auditor utility module to process lines and append/ensure the comment 'thi is a python app'.
"""

import os


def audit_line(line: str) -> str:
    """
    Appends or ensures the comment 'thi is a python app' is added to the line.
    Preserves trailing newline if present.
    """
    comment = "# thi is a python app"
    # Check if newline is at the end
    has_newline = line.endswith("\n")
    stripped_line = line.rstrip("\r\n")

    # If line is empty or whitespace-only, we can still comment it or keep it
    if not stripped_line:
        return f"{comment}\n" if has_newline else comment

    # If comment is already present, don't duplicate it unnecessarily
    if comment in stripped_line:
        return line

    # Append comment with a space separator
    updated = f"{stripped_line} {comment}"
    return f"{updated}\n" if has_newline else updated


def process_file(file_path: str) -> None:
    """
    Reads a file and edits each line to add the comment 'thi is a python app'.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    processed_lines = [audit_line(line) for line in lines]

    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(processed_lines)
