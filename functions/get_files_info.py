import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    # outside
    abs_work = os.path.abspath(working_directory)
    abs_full = os.path.abspath(full_path)
    if not abs_work in abs_full:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    # not dir
    if not os.path.isdir(abs_full):
        return f'Error: "{directory}" is not a directory'
    
    dir_name = directory
    if directory == '.':
        dir_name = "current"
    contents = f"Result for {dir_name} directory:\n"
    try:
        for file in os.listdir(abs_full):
            size = os.path.getsize(os.path.join(abs_full, file))
            type = os.path.isdir(os.path.join(abs_full, file))
            contents += f"{file}: file_size={size}, is_dir={type}\n"
        return contents
    except Exception as e:
        return f"Error listing files: {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
