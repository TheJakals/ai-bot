import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Return the content of a specific file given that it is a valid files and is in the current working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file that the content is expected to be read from with any directory structure after the root working directory.",
            ),
        },
    ),
)



def get_file_content(working_directory, file_path):
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'


        is_file = os.path.isfile(target_dir)
        if not is_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'


        with open(target_dir) as f:
            content = f.read(10000)
            # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            
        return content 
    except:
        return "Error: there was an error reading the file."
