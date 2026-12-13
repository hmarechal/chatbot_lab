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
