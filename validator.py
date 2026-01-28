from jsonschema import validate
from output_schema import AGENT_SCHEMA

def validate_agent_output(response: dict):
    """
    Ensures agent always returns safe structured JSON.
    """

    validate(instance=response, schema=AGENT_SCHEMA)
    return True
