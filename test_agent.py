from agent import run_agent


def test_tool_calling():
    print("Running Test Harness...")

    response = run_agent("password: Hello123@")

    assert response["tool_used"] == "password_strength_tool"
    assert response["output"]["status"] == "success"

    print(" All Tests Passed!")


if __name__ == "__main__":
    test_tool_calling()
