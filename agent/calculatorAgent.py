from ollama import chat

from agent.prompts import PROMPT
from tools.registry import AVAILABLE_TOOLS,TOOL_DEFINITIONS

MODEL = "qwen3:8b"
MAX_ITERATIONS = 10

def run_agent(user_input: str) -> str:
    messages = [
        {"role":"system","content":PROMPT},
        {"role":"user","content":user_input}
    ]

    last_result = None
    tool_executed = False

    for _ in range(MAX_ITERATIONS):
        response = chat(
            model=MODEL,
            messages=messages,
            tools=TOOL_DEFINITIONS,
            think=False
        )
        messages.append(response.message)
        tool_calls = response.message.tool_calls or []

        if not tool_calls:
            if not tool_executed:
                return "Request rejected. No tools were used."
            return f"Calculation result: {last_result}"

        if len(tool_calls) != 1:
            raise RuntimeError("Cannot run more than one tool in a step")

        call = tool_calls[0]
        function_name = call.function.name
        arguments = call.function.arguments

        function = AVAILABLE_TOOLS.get(function_name)

        if function is None:
            raise ValueError(f"Unsupported function: {function_name}")
        try:
            last_result = function(**arguments)
            tool_executed = True
        except Exception as err:
            messages.append({
            "role":"tool",
            "tool_name":function_name,
            "content":f"Error: {type(err).__name__}: {err}"
            })
            continue
        messages.append({
            "role":"tool",
            "tool_name":function_name,
            "content":str(last_result)
        })
    return last_result