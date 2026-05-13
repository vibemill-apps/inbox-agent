# ── Utility helpers for InboxOverlord ────────────────────────────

def format_inbox_summary(emails: list[dict]) -> str:
    """Format a list of email dicts into a digest string."""
    if not emails:
        return "📭 Your inbox is empty. The Overlord is bored."
    lines = []
    for e in emails:
        lines.append(f"- **{e.get('subject', 'No subject')}** from {e.get('from', 'unknown')} — {e.get('category', 'uncategorized')}")
    return "\n".join(lines)

def default_rules() -> str:
    """Return the default rule set as a readable string."""
    return """
    - Auto-reply to recruiting emails: polite decline template.
    - Summarize newsletters into a bullet-point digest.
    - Flag emails from professors/department heads as URGENT.
    - Draft replies for routine confirmations, shipping, password resets.
    - Compose new emails on demand.
    """
