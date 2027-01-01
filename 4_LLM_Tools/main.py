from ollama import Client
from config import DEFAULT_TEMPERATURE,MODEL_NAME,DEFAULT_SYSTEM_PROMPT
from assistant import FILE_READ_TOOL_SCHEMA,TOOL_REGISTRY

client = Client(host="http://localhost:11434")

def run_query(query:str)->None:
    response = client.chat(
        model=MODEL_NAME,
        messages=[{"role":"system","content":DEFAULT_SYSTEM_PROMPT},{"role":"user","content":query}],
        options= {"temperature": DEFAULT_TEMPERATURE},
        tools = [FILE_READ_TOOL_SCHEMA],
    )
    
    if response.get("message", {}).get("tool_calls"):
        print(response.get("message", {}).get("tool_calls"))
        for tool in response["message"]["tool_calls"]:
            function_name = tool["function"]["name"]  # read_text_file
            arguments = tool["function"]["arguments"]  # args

            # execute the function matching the name
            tool_func = TOOL_REGISTRY[function_name]
            tool_result = tool_func(**arguments)
            
            print("tool_result: ",tool_result)
    else:
        print("AI:",response["message"]["content"])
        
if __name__ =="__main__":
    while True:
        ip = input("user: ").strip().lower()
        if(ip=="exit"):
            break
        run_query(ip)
        
        
        
