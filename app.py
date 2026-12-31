import sys

import gradio as gr

from ai_client import ask_groq, make_fake_ask
from config import TONES
from service import polish

ask_fn = make_fake_ask() if "--fake" in sys.argv else ask_groq


def run(text, tone):
    return polish(text, tone, ask_fn)


with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
    gr.Markdown("# AI 自傳修飾小幫手")
    gr.Markdown("使用說明：貼上 50-800 字的自傳或申請動機，選擇語氣後按「開始改寫」，即可取得改寫結果與 3 條建議。")

    text_input = gr.Textbox(label="原文", lines=10, placeholder="貼上自傳或申請動機（50–800 字）")
    tone_input = gr.Dropdown(choices=TONES, label="語氣", value=TONES[0])
    button = gr.Button("開始改寫")
    message_output = gr.Textbox(label="訊息")
    rewritten_output = gr.Textbox(label="改寫結果", lines=10)
    suggestions_output = gr.Textbox(label="修改建議", lines=5)
    button.click(
        run,
        inputs=[text_input, tone_input],
        outputs=[message_output, rewritten_output, suggestions_output],
    )

if __name__ == "__main__":
    demo.launch()
