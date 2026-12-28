# AI Personal Assistant Agent

def calculator_tool(a, b):
    return a + b

def greeting_tool():
    return "Hello! I am your AI Assistant."

def ai_agent(task):
    print("Understanding task:", task)

    if "add" in task.lower():
        result = calculator_tool(10, 20)
        return f"Tool executed. Result: {result}"

    elif "hello" in task.lower():
        return greeting_tool()

    else:
        return "I don't understand this task yet."

# Run AI Agent
task = input("Enter your task: ")

result = ai_agent(task)

print("AI Agent Response:", result)
