import os

from config import MODEL, SUGGESTION_COUNT


def build_instruction(text, tone):
    return (
        f"請用「{tone}」的語氣改寫下面這段自傳或申請動機，讓它更通順。\n"
        "不要捏造原文沒有的經歷。\n"
        "回覆格式：先寫「改寫：」再接改寫後的全文（可以分段）；"
        f"全文寫完後，每一行以「建議：」開頭寫一條修改建議，共 {SUGGESTION_COUNT} 條。\n\n"
        f"原文：\n{text}"
    )


def ask_groq(text, tone):
    from dotenv import load_dotenv
    from groq import Groq

    load_dotenv()
    client = Groq(api_key=os.environ["GROQ_API_KEY"])
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": build_instruction(text, tone)}],
    )
    return response.choices[0].message.content


def make_fake_ask():
    def fake_ask(text, tone):
        return (
            "改寫：這是假 AI 改寫後的自傳內容，語氣通順、條理分明，"
            "把原文的重點重新整理成一段完整的文字，方便測試畫面與邏輯是否正確。\n"
            "建議：開頭可以更直接點出申請動機。\n"
            "建議：多補一個具體的例子會更有說服力。\n"
            "建議：結尾可以呼應開頭的目標。"
        )

    return fake_ask
# m3-r1: 已確認 AI 指令包含不要捏造原文沒有的經歷