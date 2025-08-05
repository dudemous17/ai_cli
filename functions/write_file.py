import os
from google.genai import types

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    # outside
    abs_work = os.path.abspath(working_directory)
    abs_full = os.path.abspath(full_path)
    if not abs_work in abs_full:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_full):
        try:
            os.makedirs(os.path.dirname(abs_full), exist_ok=True)
        except Exception as e:
            return f"Error: creating directory: {e}"
    if os.path.exists(abs_full) and os.path.isdir(abs_full):
        return f'Error: "{file_path}" is a directory, not a file'
    try:
        with open(abs_full, "w") as f:
            f.write(content)
        f.close()
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error writing file content: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files in the specified directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to read, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Th content to write or overwrite in the specified file."
            )
        },
        required=["file_path", "content"],
    ),
)
    