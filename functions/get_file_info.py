import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):

    abs_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path, directory))
    valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory\n'

    is_directory = os.path.isdir(target_dir)
    if not is_directory:
        return f'Error: "{directory}" is not a directory\n'


    return_str = ""
    for item in os.listdir(target_dir):
        filepath = os.path.join(target_dir, item)
        return_str = return_str + f'- {item}: file size={os.path.getsize(filepath)}, is_dir={os.path.isdir(filepath)}\n' 
    return return_str


