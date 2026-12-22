Use:

Make sure to have a running instance of ollama in your environment, preferably 0.6.5 as this has been tested and is compatible with the target LLM.
I have used qwen3:8b for this and the current configuration requires this specific model. This will change to an env after some more testing is done to ensure smaller models function fine.

This can be quickly set up with the following:

  pip install ollama==0.6.5
  
  ollama pull qwen3:8b
  
  ollama run qwen3:8b

A user may request any mathematical operation that can be expressed with any operations included in tools.operations.py. Currently that includes the following:
   -add
   -subtact
   -multiply
   -divide
   -round

The agentic AI will work with these tools to accomplish squares or other feasible requests, but anything outside of its scope will be rejected.
Up to 10 operations may be performed.

Users may comment out the Think=False parameter to get a better breakdown for debugging purposes, however this is turned off to improve performance and reduce token load.

Users can type `quit` or `exit` to terminate the program.
