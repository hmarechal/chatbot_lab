"""Edit only the TODOs for this lab. No asynchronous code required."""

def build_messages(system_prompt, history, user_message, memory_enabled):
    messages = [{"role": "system", "content": system_prompt}]
    if memory_enabled:
        for exchange in history[-6:]:
            messages.extend(exchange)
    messages.append({"role": "user", "content": user_message})
    return messages

def configure_thinking(payload, enabled, budget):
    payload["chat_template_kwargs"] = {"enable_thinking": enabled}
    if enabled:
        payload["reasoning_budget_tokens"] = budget

def configure_tools(payload, enabled, schema):
    # TODO: include the supplied schema only when enabled.
    pass


def allowed_tool(name, enabled):
    # TODO: allow only generate_image, and only when enabled.
    return False
