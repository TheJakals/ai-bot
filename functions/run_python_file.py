import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file and return the output of that file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file that the content is expected to be read from with any directory structure after the root working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="This is the array of args that the python file expecst to be able to run the code."
            ),
        },
    ),
)



def run_python_file(working_directory, file_path, args=None):
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]
        if not args == None:
            command.extend(args)
        
        result = subprocess.run(command, text=True, timeout=30, capture_output=True, cwd=abs_path) 
        if not result.returncode == 0:
            return f'Process exited with code {result.returncode}'

        if not result.stdout and not result.stderr:
            return f'No output produced' 

        return f'STDOUT: {result.stdout}\nSTDERR: {result.stderr}'

    except Exception as e:
        return f'Erros: executing python file {e}'

