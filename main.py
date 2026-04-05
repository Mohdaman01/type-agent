import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import MAX_ITERATIONS
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function


def generate_content(client,messages):
    
    resObject = client.models.generate_content(model="gemini-2.5-flash",contents=messages,config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt))

    return resObject 


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError()

    client = genai.Client(api_key=api_key)

    # defaultPrompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

    parser = argparse.ArgumentParser(description="Agent that interacts with the Gemini API")
    parser.add_argument("user_prompt", type=str, help="The prompt to send to the Gemini API")
    parser.add_argument("--verbose", action="store_true", help="Enable versbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user",parts=[types.Part(text=args.user_prompt)])]

    try: 

        for _ in range(MAX_ITERATIONS):
            function_call_result_list = []

            res = generate_content(client=client,messages=messages)

            if len(res.candidates) > 0:
                for candidate in res.candidates:
                    messages.append(candidate)

            metaData = res.usage_metadata

            if metaData is not None:
                if res.function_calls != None:
                    for function_call in res.function_calls:

                        function_call_result = call_function(function_call,verbose=args.verbose)

                        function_call_result_parts = function_call_result.parts

                        if not function_call_result_parts:
                            raise Exception("Error: Agent response parts list is None")
                        
                        function_call_result_parts_item_response_obj = function_call_result.parts[0].function_response

                        if function_call_result_parts_item_response_obj is None:
                            raise Exception("Error: Agent response parts item response object is None")
                        
                        function_call_result_parts_item_response_obj_response = function_call_result_parts_item_response_obj.response

                        if function_call_result_parts_item_response_obj_response is None:
                            raise Exception("Error: Agent response parts list item response object response is None")
                        
                        function_call_result_list.append(function_call_result.parts[0])

                        if args.verbose:
                            print(f"-> {function_call_result.parts[0].function_response.response}")

                else: 
                    if args.verbose:
                        print(f"User prompt: {args.user_prompt}")
                        print(f"Prompt tokens: {metaData.prompt_token_count}\nResponse tokens: {metaData.candidates_token_count}")
                        print(f"Final response: {res.text}")
            
                    else:
                        print(f"Final response: {res.text}")
                    return
                messages.append(types.Content(role="user", parts=function_call_result_list))
            else:
                raise RuntimeError("API Request Failed!!")
        print(f"Error: Maximum iterations reached without a final response.")
        exit(1)

    except Exception as e:
        print(f"Error: {str(e)}")
        exit(1)

if __name__ == "__main__":
    main()
