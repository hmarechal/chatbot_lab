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
    if enabled:
        payload["tools"] = [schema]
        payload["tool_choice"] = "auto"
        payload["parallel_tool_calls"] = False


def allowed_tool(name, enabled):
    return enabled and name == "generate_image"
