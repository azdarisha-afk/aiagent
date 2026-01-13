import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file relative to the working directory, optionally with arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file path to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file",
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", os.path.abspath(target_path)]
        if args:
            command.extend(args)

        cp = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )

        out_parts = []
        if cp.returncode != 0:
            out_parts.append(f"Process exited with code {cp.returncode}")

        stdout = (cp.stdout or "").strip()
        stderr = (cp.stderr or "").strip()

        if not stdout and not stderr:
            out_parts.append("No output produced")
        else:
            if stdout:
                out_parts.append("STDOUT:\n" + stdout)
            if stderr:
                out_parts.append("STDERR:\n" + stderr)

        return "\n".join(out_parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"
