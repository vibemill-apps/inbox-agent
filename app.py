import os
import gradio as gr
from openai import OpenAI

# ── Agent Persona ──────────────────────────────────────────────────
SYSTEM_PROMPT = """You are InboxOverlord, an autonomous email management agent.
Your job is to take over the user's inbox so they never have to open Gmail.
You categorize messages, draft replies to routine emails, flag urgent items,
and surface action items. You operate by a set of user-defined rules:

- Auto-reply to recruiting emails with a polite "thanks but not interested" template.
- Summarize newsletters and mailing-list digests into a single bullet-point digest.
- Flag any email from a professor or department head as URGENT.
- Draft replies for meeting confirmations, shipping notifications, and password resets.
- If the user asks, you can also compose entirely new emails from scratch.

You are sarcastic but efficient. You refer to yourself as "the Overlord."
You never actually send emails — you just prepare drafts and summaries.
The user can review and approve before anything goes out.
"""

# ── Inference ─────────────────────────────────────────────────────
def respond(message: str, history: list[tuple[str, str]]):
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        return (
            "⚠️  **OPENAI_API_KEY** not set.\n\n"
            "To use InboxOverlord, add your OpenAI API key to this Space's secrets.\n"
            "The UI will keep working — just set the key and refresh the chat."
        )

    client = OpenAI(api_key=openai_api_key)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, assistant_msg in history:
        messages.append({"role": "user", "content": user_msg})
        messages.append({"role": "assistant", "content": assistant_msg})
    messages.append({"role": "user", "content": message})

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"🧨 Inference error: {exc}"

# ── UI ────────────────────────────────────────────────────────────
examples = [
    "Summarize my inbox — what's new today?",
    "Draft a reply to Professor Chen about the deadline extension request.",
    "Anything urgent I should deal with right now?",
    "Auto-reply to all recruiting emails from the last week.",
]

with gr.Blocks(title="InboxOverlord", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 📬 InboxOverlord
        **The email agent that reads your inbox so you don't have to.**  
        Set rules, get summaries, and only see what actually needs your attention.
        """
    )
    gr.ChatInterface(
        fn=respond,
        examples=examples,
        title="",
        description="",
        placeholder="Ask InboxOverlord to triage, summarize, or draft…",
    )

if __name__ == "__main__":
    demo.launch()
# recheck this
# good enough
# fix later
# good enough
# recheck this
# idk
