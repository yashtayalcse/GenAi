import json
from pathlib import Path
from datetime import datetime
from ollama import Client

dir=Path("./data")
dir.mkdir(exist_ok=True)
config_file_path = dir/"config.json"
log_file_path = dir/"execution_logs.json"

default_config = {
    "model": "llama3.2",
    "temperature": 0.7,
}

if (not config_file_path.is_file()):
  with open(config_file_path, "w") as f:
    json.dump(default_config, f, indent=4)
  
with open(config_file_path, "r") as f:
  loaded_config = json.load(f)

def log_execution(query:str, duration:int)-> None:
  try:
    log_entry = {
      "timestamp": datetime.now().isoformat(),
      "status": "SUCCESS",
      "prompt_used": query,
      "duration_seconds": duration,  # Placeholder for duration
    }
    logs=[]
    try:
      if(log_file_path.is_file()):
            with open(log_file_path, "r") as f:
              logs=json.load(f)
    except Exception as e:
      print(f"Error reading log file: {e}")
    
    logs.append(log_entry)
    with open(log_file_path, "w") as f:
      json.dump(logs, f, indent=4)
  except Exception as e:
    print(f"Error logging execution: {e}")
    
def run_query(query:str)-> None:
  client = Client()
  response = client.generate(
    model=loaded_config["model"],
    prompt=query,
    options={
      "temperature":loaded_config["temperature"],
    }
  )
  log_execution(query, round(response.total_duration*0.000000001,5)) # nanoseconds
  print("Response:", response.response)
  
if __name__ == "__main__":
  user_query = input("Enter your query: ")
  run_query(user_query)