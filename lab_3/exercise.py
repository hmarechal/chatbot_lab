"""Edit only the TODOs for this lab. No asynchronous code required."""

def build_messages(system_prompt, history, user_message, memory_enabled):
    # TODO: start the list with the system message.
    messages = []
    messages.append({"role": "user", "content": user_message})
    return messages

def configure_thinking(payload, enabled, budget):
    payload["chat_template_kwargs"] = {"enable_thinking": False}
