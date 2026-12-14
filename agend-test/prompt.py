from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv

load_dotenv()

# 问题
question = "写一首关于春天的四句诗"

model = init_chat_model(
    os.getenv("DASHSCOPE_API_MODEL"),
    model_provider="openai",
    base_url=os.getenv("DASHSCOPE_API_URL"),
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    temperature=0,
)

for i in range(10):
    response = model.invoke(question)
    print(f"第 {i + 1} 次生成结果：{response.content}\n")

model2 = init_chat_model(
    os.getenv("DASHSCOPE_API_MODEL"),
    model_provider="openai",
    base_url=os.getenv("DASHSCOPE_API_URL"),
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    temperature=1,
)

for i in range(10):
    response = model2.invoke(question)
    print(f"第 {i + 1} 次生成结果：{response.content}\n")



