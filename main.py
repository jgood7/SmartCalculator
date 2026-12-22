from agent.calculatorAgent import run_agent

def main() -> None:
    while True:
        user_input = input("\nRequest here: ")
        if user_input.lower in ("quit","exit"):
            break
        try:
            result = run_agent(user_input)
            print(result)

        except Exception as err:
            print(f"Error: {err}")

if __name__=="__main__":
    main()