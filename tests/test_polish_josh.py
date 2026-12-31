from ai_client import make_fake_ask
from config import TONES
from service import polish


def test_polish_with_fake_ai_returns_output():
    sample_text = "我是一位資訊管理學系的學生，平時喜歡寫 Python 與開發網頁專案，希望能透過這份實習累積更多實務開發經驗。"
    tone = TONES[0]
    ask_fn = make_fake_ask()

    message, rewritten, suggestions = polish(sample_text, tone, ask_fn)

    assert rewritten
    assert suggestions
