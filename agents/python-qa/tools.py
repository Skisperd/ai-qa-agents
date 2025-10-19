"""
Tools for the QA Agent
Provides file operations, command execution, and other utilities
"""

import os
import subprocess
from pathlib import Path
from typing import Dict, Any, List
import json


class ToolExecutor:
    """Executes tools requested by the agent"""

    def __init__(self, workspace_dir: str = "."):
        self.workspace_dir = Path(workspace_dir).resolve()
        self.command_history = []

    def read_file(self, file_path: str, start_line: int = None, end_line: int = None) -> Dict[str, Any]:
        """
        Read contents of a file

        Args:
            file_path: Path to the file
            start_line: Optional start line (1-indexed)
            end_line: Optional end line (1-indexed)
        """
        try:
            full_path = (self.workspace_dir / file_path).resolve()

            # Security check - must be within workspace
            if not str(full_path).startswith(str(self.workspace_dir)):
                return {"success": False, "error": "Access denied: File outside workspace"}

            with open(full_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            if start_line or end_line:
                start = (start_line - 1) if start_line else 0
                end = end_line if end_line else len(lines)
                lines = lines[start:end]

            content = ''.join(lines)

            return {
                "success": True,
                "file_path": file_path,
                "content": content,
                "total_lines": len(lines)
            }
        except FileNotFoundError:
            return {"success": False, "error": f"File not found: {file_path}"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def write_file(self, file_path: str, content: str, create_dirs: bool = True) -> Dict[str, Any]:
        """
        Write content to a file

        Args:
            file_path: Path to the file
            content: Content to write
            create_dirs: Whether to create parent directories
        """
        try:
            full_path = (self.workspace_dir / file_path).resolve()

            # Security check
            if not str(full_path).startswith(str(self.workspace_dir)):
                return {"success": False, "error": "Access denied: File outside workspace"}

            if create_dirs:
                full_path.parent.mkdir(parents=True, exist_ok=True)

            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(content)

            return {
                "success": True,
                "file_path": file_path,
                "bytes_written": len(content.encode('utf-8'))
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def edit_file(self, file_path: str, old_text: str, new_text: str) -> Dict[str, Any]:
        """
        Replace text in a file (similar to Claude Code Edit tool)

        Args:
            file_path: Path to the file
            old_text: Text to find and replace
            new_text: Replacement text
        """
        try:
            # First read the file
            result = self.read_file(file_path)
            if not result["success"]:
                return result

            content = result["content"]

            # Check if old_text exists
            if old_text not in content:
                return {
                    "success": False,
                    "error": f"Text not found in file. Make sure the old_text matches exactly."
                }

            # Replace
            new_content = content.replace(old_text, new_text, 1)  # Replace only first occurrence

            # Write back
            write_result = self.write_file(file_path, new_content, create_dirs=False)

            if write_result["success"]:
                return {
                    "success": True,
                    "file_path": file_path,
                    "changes": f"Replaced text in {file_path}"
                }
            else:
                return write_result

        except Exception as e:
            return {"success": False, "error": str(e)}

    def run_command(self, command: str, timeout: int = 30) -> Dict[str, Any]:
        """
        Execute a shell command

        Args:
            command: Command to execute
            timeout: Timeout in seconds
        """
        try:
            # Add to history
            self.command_history.append(command)

            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=self.workspace_dir
            )

            return {
                "success": result.returncode == 0,
                "command": command,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "return_code": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {"success": False, "error": f"Command timed out after {timeout}s"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def list_directory(self, directory: str = ".", pattern: str = "*") -> Dict[str, Any]:
        """
        List files in a directory

        Args:
            directory: Directory to list
            pattern: Glob pattern to match
        """
        try:
            full_path = (self.workspace_dir / directory).resolve()

            # Security check
            if not str(full_path).startswith(str(self.workspace_dir)):
                return {"success": False, "error": "Access denied: Directory outside workspace"}

            files = []
            dirs = []

            for item in full_path.glob(pattern):
                rel_path = item.relative_to(self.workspace_dir)
                if item.is_file():
                    files.append({
                        "name": item.name,
                        "path": str(rel_path),
                        "size": item.stat().st_size
                    })
                elif item.is_dir():
                    dirs.append({
                        "name": item.name,
                        "path": str(rel_path)
                    })

            return {
                "success": True,
                "directory": directory,
                "files": files,
                "directories": dirs,
                "total": len(files) + len(dirs)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def search_files(self, pattern: str, directory: str = ".", file_pattern: str = "*") -> Dict[str, Any]:
        """
        Search for text pattern in files (grep-like)

        Args:
            pattern: Text pattern to search
            directory: Directory to search in
            file_pattern: File pattern to include
        """
        try:
            full_path = (self.workspace_dir / directory).resolve()

            matches = []

            for file_path in full_path.rglob(file_pattern):
                if file_path.is_file():
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            for line_num, line in enumerate(f, 1):
                                if pattern.lower() in line.lower():
                                    rel_path = file_path.relative_to(self.workspace_dir)
                                    matches.append({
                                        "file": str(rel_path),
                                        "line": line_num,
                                        "content": line.strip()
                                    })
                    except (UnicodeDecodeError, PermissionError):
                        continue

            return {
                "success": True,
                "pattern": pattern,
                "matches": matches[:50],  # Limit to 50 matches
                "total_matches": len(matches)
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_available_tools(self) -> List[Dict[str, str]]:
        """Get list of available tools with descriptions"""
        return [
            {
                "name": "read_file",
                "description": "Read contents of a file",
                "usage": "read_file(file_path='path/to/file.py')"
            },
            {
                "name": "write_file",
                "description": "Write content to a file",
                "usage": "write_file(file_path='path/to/file.py', content='...')"
            },
            {
                "name": "edit_file",
                "description": "Replace text in a file",
                "usage": "edit_file(file_path='file.py', old_text='...', new_text='...')"
            },
            {
                "name": "run_command",
                "description": "Execute a shell command",
                "usage": "run_command(command='npm test')"
            },
            {
                "name": "list_directory",
                "description": "List files in a directory",
                "usage": "list_directory(directory='.', pattern='*.py')"
            },
            {
                "name": "search_files",
                "description": "Search for text in files",
                "usage": "search_files(pattern='TODO', file_pattern='*.py')"
            }
        ]

    def execute_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """Execute a tool by name with arguments"""
        tool_methods = {
            "read_file": self.read_file,
            "write_file": self.write_file,
            "edit_file": self.edit_file,
            "run_command": self.run_command,
            "list_directory": self.list_directory,
            "search_files": self.search_files
        }

        if tool_name not in tool_methods:
            return {"success": False, "error": f"Unknown tool: {tool_name}"}

        try:
            return tool_methods[tool_name](**kwargs)
        except TypeError as e:
            return {"success": False, "error": f"Invalid arguments: {str(e)}"}
