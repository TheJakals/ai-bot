from google.genai import types
from functions.get_file_content import get_file_content
from functions.get_file_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")


    function_map = {
            "get_file_content" : get_file_content,
            "get_files_info" : get_files_info,
            "write_file" : write_file,
            "run_python_file" : run_python_file,
    }

    func_call_name = function_call.name or ""
    if not func_call_name in function_map:
        return types.Content(
            role="tool",
                parts=[
                    types.Part.from_function_response(
                    name=func_call_name,
                    response={"error": f"Unknown function: {func_call_name}"},
                )
            ],
        )

    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    function_result = function_map[func_call_name](**args)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=func_call_name,
                response={"result": function_result},
            )
        ],
    )

    
