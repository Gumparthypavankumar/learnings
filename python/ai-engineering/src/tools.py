from datetime import datetime

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z%z")

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Return current date and time as formatted string",
            "parameters": { "type": "object", "properties": {}},
        }
    }
]

NAME_TO_CALL = {
    "get_current_time": get_current_time
}
