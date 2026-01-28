import json
from tools import password_strength_tool
from validator import validate_agent_output


def run_agent(user_query: str) -> dict:
    """
    AI Agent Workflow:
    - Detect tool needed
    - Run tool safely
    - Return structured JSON output
    """

    if "password" in user_query.lower():
        password = user_query.split(":")[-1].strip()

        tool_result = password_strength_tool(password)

        response = {
            "agent": "Primetrade Tool Agent",
            "tool_used": "password_strength_tool",
            "input": password,
            "output": tool_result
        }

        validate_agent_output(response)
        return response

    return {
        "agent": "Primetrade Tool Agent",
        "tool_used": "none",
        "input": user_query,
        "output": {"status": "fail", "message": "No tool matched"}
    }


if __name__ == "__main__":
    print("=== Tool-Calling Agent Prototype ===")
    query = input("Enter request (example: password: Hello123@): ")

    result = run_agent(query)

    print("\n Safe Structured Output:")
    print(json.dumps(result, indent=4))
