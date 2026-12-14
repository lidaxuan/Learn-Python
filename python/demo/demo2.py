from email import message

import gradio as gr
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from a .env file
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/compatible-mode/v1"
)


# openai.api_key = os.getenv("OPENAI_API_KEY")
def get_completion(prompt, history):
    messages = [
        {"role": "system", "content": "现在你是个专业幼师，回答问题时请用中文,所有问题简单回答即可。"},
    ]
    messages.extend(history)
    messages.append({"role": "user", "content": prompt})
    completion = client.chat.completions.create(
        model="qwen4-max",
        messages=messages
    )
    return completion.choices[0].message.content


def reverse_text(input_text):
    return input_text[::-1]


# demo = gr.Interface(fn=get_completion, inputs="text", outputs="text")
demo = gr.ChatInterface(
    fn=get_completion,
    type="messages",
    title="幼师助手",
    examples=["今天天气怎么样？"]
)

if __name__ == "__main__":
    demo.launch()
