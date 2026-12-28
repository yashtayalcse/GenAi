from assistant import BoundedMemoryAssistant

def main():
  assist = BoundedMemoryAssistant()
  while True:
    try:
      ip = input().strip().lower()
      if(ip==""):continue
      # commands
      if(ip=="clear"): 
        assist.clean_memory()
        break
      elif ip[0:6]=='export':
        assist.export_session(ip[6:].strip())
        break
      elif ip[0:6]=='import':
        assist.import_session(ip[6:].strip())
        continue
      assist.chat_stream(ip)
    except KeyboardInterrupt:
        print("\nExiting.")
        break
    except Exception as e:
        print(f"\n[Error]: {e}")

if __name__=="__main__":
  main()