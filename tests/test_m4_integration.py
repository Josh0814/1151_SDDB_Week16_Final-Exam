from service import polish

SAMPLE_TEXT = "我是一位就讀資訊管理系的大學生，平時熱愛寫程式與參加社團活動，在專案開發過程中學會了團隊合作與解決問題的能力，希望能申請貴公司的實習機會。"


def test_polish_success_with_fake_ai():
    def fake_ask(text, tone):
        return (
            "改寫：我是資訊管理系學生，擅長程式開發與團隊協作，期望能加入貴公司實習。\n"
            "建議：語氣更精簡\n"
            "建議：突出專案成果\n"
            "建議：補充具體技能"
        )

    message, rewritten, suggestions = polish(SAMPLE_TEXT, "正式", fake_ask)

    assert "改寫完成" in message
    assert "送出前請再自己讀一遍。" in message
    assert "我是資訊管理系學生" in rewritten
    assert "1. 語氣更精簡" in suggestions
    assert "2. 突出專案成果" in suggestions
    assert "3. 補充具體技能" in suggestions


def test_polish_ai_failure():
    def failing_ask(text, tone):
        raise RuntimeError("AI error")

    message, rewritten, suggestions = polish(SAMPLE_TEXT, "正式", failing_ask)

    assert message == "AI 暫時無法回應，請稍後再試。"
    assert rewritten == ""
    assert suggestions == ""


def test_polish_invalid_format():
    def bad_format_ask(text, tone):
        return "這是一段沒有依照格式回覆的文字"

    message, rewritten, suggestions = polish(SAMPLE_TEXT, "正式", bad_format_ask)

    assert message == "AI 回覆格式不正確，請再試一次。"
    assert rewritten == ""
    assert suggestions == ""