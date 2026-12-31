from config import MAX_CHARS, MIN_CHARS, SUGGESTION_COUNT, TONES


def count_chars(text):
    return len("".join(text.split()))


def parse_reply(reply):
    if "改寫：" not in reply:
        return None, []
    body = reply.split("改寫：", 1)[1]
    rewritten_lines = []
    suggestions = []
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("建議："):
            suggestions.append(stripped[len("建議："):].strip())
        elif not suggestions:
            rewritten_lines.append(line)
    rewritten = "\n".join(rewritten_lines).strip()
    return rewritten, suggestions[:SUGGESTION_COUNT]


def polish(text, tone, ask_fn):
    if not text or not text.strip():
        return "請先貼上自傳內容。", "", ""
    original_count = count_chars(text)
    if original_count < MIN_CHARS:
        return "內容太短，請至少寫 50 字。", "", ""
    if original_count > MAX_CHARS:
        return "內容太長，請在 800 字以內。", "", ""
    if tone not in TONES:
        return "請選擇語氣。", "", ""
    try:
        reply = ask_fn(text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", ""
    rewritten, suggestions = parse_reply(reply)
    if rewritten is None:
        return "AI 回覆格式不正確，請再試一次。", "", ""
    rewritten_count = count_chars(rewritten)
    message = f"改寫完成，共 {rewritten_count} 字。送出前請再自己讀一遍。"
    if rewritten_count > original_count * 1.5:
        message += "改寫後比原文長很多，請確認內容。"
    suggestions_text = "\n".join(
        f"{i}. {s}" for i, s in enumerate(suggestions, start=1)
    )
    return message, rewritten, suggestions_text
