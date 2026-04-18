import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types 
from prompts import system_prompt
from functions.call_functions import available_functions
from functions.call_function import call_function

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Gemini API Key is not fount")
    client = genai.Client(api_key=api_key)


    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        function_call_results = []
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0, tools=[available_functions]))

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        messages.append(types.Content(role="user", parts=function_call_results))

        if response.usage_metadata is None:
            raise RuntimeError("There was an error making the API call")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")
        if not response.function_calls == None:
                for call in response.function_calls:
                    print(f"Calling function: {call.name}({call.args})")
                    call_function_result = call_function(call) 
                    if call_function_result.parts is None:
                        raise ValueError("There is no result from the function call")
                    if call_function_result.parts[0].function_response is None:
                        raise ValueError("There is no response from the function call")
                    if call_function_result.parts[0].function_response.response is None:
                        raise ValueError("There is no response from the function call")
                    function_call_results.append(call_function_result.parts[0])
                    messages.append(types.Content(role="user", parts=function_call_results))
                    if args.verbose:
                        print(f"-> {call_function_result.parts[0].function_response.response}")
        else:
            print(response.text)
            return

    print("There was an issue getting a response for the AI")
    exit(1)




if __name__ == "__main__":
    main()
