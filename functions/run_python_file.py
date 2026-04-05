import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try: 
        abs_working_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working_path,file_path))

        if os.path.commonpath([abs_working_path,target_file_path]) != abs_working_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_file_path) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        fileName = os.path.basename(target_file_path)
        if not fileName.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file_path]

        if args != None:
            command.extend(args)
        
        subProcessobj =  subprocess.run(command,cwd=abs_working_path,capture_output=True,text=True,timeout=30)

        resultString = []
        
        if subProcessobj.returncode != 0:
            resultString.append(f'Process exited with code {subProcessobj.returncode}')
        if not subProcessobj.stdout and not subProcessobj.stderr:
            resultString.append("No output produced")
        else:
            resultString.append(f'STDOUT: {subProcessobj.stdout}')
            resultString.append(f'STDERR: {subProcessobj.stderr}')
        return "\n".join(resultString)

    except Exception as e:
        return f'Error: {str(e)}'
    
schema_run_python_file = types.FunctionDeclaration(name="run_python_file",
    description="Executes a specified Python file relative to the working directory with optional command-line arguments, and returns the standard output and error",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python file",
            )
        },
        required=["file_path"]
    ))