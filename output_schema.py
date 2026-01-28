AGENT_SCHEMA = {
    "type": "object",
    "properties": {
        "agent": {"type": "string"},
        "tool_used": {"type": "string"},
        "input": {"type": "string"},
        "output": {"type": "object"}
    },
    "required": ["agent", "tool_used", "input", "output"]
}
