from service import polish


def fake_ai(prompt):
    return "改寫：這是改寫後的自傳內容。\n建議：可以再補充具體事例。"


def test_blank_text():
    message, rewritten, suggestions = polish("", "正式", fake_ai)
    assert rewritten == ""
    assert suggestions == ""


def test_too_short_text():
    message, rewritten, suggestions = polish("太短了", "正式", fake_ai)
    assert rewritten == ""


def test_too_long_text():
    message, rewritten, suggestions = polish("字" * 801, "正式", fake_ai)
    assert rewritten == ""