from typing import List,Dict
from pathlib import Path
import json
from config import (
    MODEL_NAME,
    OLLAMA_HOST,
    DEFAULT_SYSTEM_PROMPT,
    DEFAULT_TEMPERATURE,
)
from ollama import Client, ResponseError

class BoundedMemoryAssistant:
  def __init__(self,system_prompt:str=DEFAULT_SYSTEM_PROMPT):
    self.client = Client(host=OLLAMA_HOST)
    self.history: List[Dict[str,str]] = []
    self.initialise_memory()
    self.max_turns=5
    
  def initialise_memory(self): #sets up Guardrails
    self.history = [ {"role":"system", "content":DEFAULT_SYSTEM_PROMPT} ]
  
  def prune_memory(self):
    if(len(self.history)> (2*self.max_turns+1)):
      del self.history[1:3]
      
  def add_message(self, role:str,content:str):
    self.history.append({"role":role,"content":content})
    self.prune_memory();
  
  def clean_memory(self):
    self.initialise_memory()
    
  def chat_stream(self,user_input: str):
    self.add_message(role="user",content=user_input)
    try:
      # print("line 34")
      stream = self.client.chat( 
        model=MODEL_NAME,
        stream=True, # True karne se->just returns the generator object
        messages=self.history,
        options={"temperature": DEFAULT_TEMPERATURE},
      )
      response=""
      print("AI:",end=" ")
      for chunk in stream: # if stream gen has any type of issue it is raised_here
          token = chunk["message"]["content"]
          print(token, flush=True, end="")
          response += token
          
      print("\n") 
      self.add_message("assistane",response)
    except ResponseError as e:
        self.history.pop()  # rollback to last user input on failure
        print(f"\n[ResponseError]: {e}")
    except Exception as e:
        self.history.pop()
        print(f"\n[Error]: {e}")
        
  def export_session(self,filepath:str):
    try:
      path = Path(filepath)
      path.parent.mkdir(parents=True, exist_ok=True)
      with path.open(mode="w") as f:
        json.dump(self.history,f,indent=4)
    except Exception as e:
      print(f"Error exporting the session: {e}")
      
  def import_session(self,filepath:str):
    try:
      with open(filepath,'r') as f:
        self.history=json.load(f)
    except Exception as e:
      print(f"Error importing the session: {e}")
  