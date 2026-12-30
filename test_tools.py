
from agent import register_tools

# Register all approved tools
tools = register_tools()

print("SMARTFLOW TOOL REGISTRY")
print("-----------------------")

# Display registered tools
for tool_name in tools:
    print("Registered Tool:", tool_name)

print("\nTesting one tool:")

result = tools["read_emails"]()

print(result)
