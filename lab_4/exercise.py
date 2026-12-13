"""Edit only the TODOs for this lab. No asynchronous code required."""

def build_messages(system_prompt, history, user_message, memory_enabled):
    messages = [{"role": "system", "content": system_prompt}]
    # TODO: include up to six completed exchanges when memory is enabled.
    messages.append({"role": "user", "content": user_message})
    return messages

def configure_thinking(payload, enabled, budget):
    payload["chat_template_kwargs"] = {"enable_thinking": False}
