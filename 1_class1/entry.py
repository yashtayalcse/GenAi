import sys
from ollama import Client
from config import MODEL_NAME, OLLAMA_HOST, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE

def run_single_query(user_prompt:str)->None:
  try:
    client = Client() #takes prompt and sends localhost request to ollama server
    print("Sending request to model...")
    response = client.generate( 
      model=MODEL_NAME,
      prompt=user_prompt,
      system=DEFAULT_SYSTEM_PROMPT,
      options={
        "temperature": DEFAULT_TEMPERATURE
      }
    )
    print("Response received:",response.response)
  except Exception as e:
    print(f"Error occurred while generating response: {e}")
    sys.exit(1)
    
if __name__ == "__main__":
  user_prompt = input("Enter your prompt: ")
  run_single_query(user_prompt)