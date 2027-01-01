from pathlib import Path
import os
WORKSPACE_DIR = "./store/"

FILE_READ_TOOL_SCHEMA = {
    "type": "function",
    "function":{
        "name":"file_read_tool",
        "description":"Reads a text file and returns the complete text.",
        "parameters":{
            "type":"object",
            "properties":{
                "filename":{
                    "type":"string",
                    "description":"name of the file"
                }
            },
            "required":["filename"],
            "additionalProperties":False
        }
    }
}

def file_read_tool(filename:str):
    try:
        safePath = os.path.abspath(os.path.join(WORKSPACE_DIR,filename))
        workspacePath = os.path.abspath(WORKSPACE_DIR)
        if not safePath.startswith(workspacePath + os.sep): return
        path = Path(safePath) 
        if(path.suffix!=".txt"):
            path = path.with_suffix(".txt")
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("r") as f:
            text = f.read()
            return text
    except Exception as e:
        print(f"error reading the filename= ,`{filename}`:Error= `{e}`")

TOOL_REGISTRY = {"file_read_tool":file_read_tool,}