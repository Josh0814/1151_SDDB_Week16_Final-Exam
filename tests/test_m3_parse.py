from service import parse_reply


def test_parse_reply_success():
    raw = (
        "改寫：這是一段改寫後的自傳內容。\n"
        "建議：開頭可以更明確點出動機。\n"
        "建議：多舉一個具體的例子。"
    )
    rewritten, suggestions = parse_reply(raw)
    assert rewritten == "這是一段改寫後的自傳內容。"
    assert suggestions == [
        "開頭可以更明確點出動機。",
        "多舉一個具體的例子。",
    ]


def test_parse_reply_missing_prefix_returns_none():
    raw = "這段回覆裡面沒有規定的開頭標記。\n建議：補上開頭。"
    rewritten, suggestions = parse_reply(raw)
    assert rewritten is None
    assert suggestions == []


def test_parse_reply_limits_suggestions_to_three():
    raw = (
        "改寫：改寫後全文。\n"
        "建議：第一條\n"
        "建議：第二條\n"
        "建議：第三條\n"
        "建議：第四條"
    )
    rewritten, suggestions = parse_reply(raw)
    assert rewritten == "改寫後全文。"
    assert len(suggestions) == 3
    