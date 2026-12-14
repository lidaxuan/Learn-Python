"""工具定义实例"""
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_core.tools import tool

import math
from datetime import datetime
load_dotenv()


import gradio as gr


@tool
def calculator(a: str, b: str, operator: str):
    """一个简单的计算器工具"""
    try:
        print("进来了：calculator")
        return str(eval(f"{a} {operator} {b}"))
        return
    except Exception as e:
        return f"Error: {e}"

@tool
def current_time():
    """返回当前时间"""
    print("进来了：current_time")
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@tool
def google_search(query: str):
    """一个简单的google搜索工具"""
    print("进来了：google_search")
    # TODO: 接入真实搜索 API，这里之前误写成了递归调用自身
    return f"Search results for {query}: (暂未接入真实搜索 API)"


# 1. 初始化模型
model = init_chat_model(
    os.getenv("DASHSCOPE_API_MODEL"),
    model_provider="openai",
    base_url=os.getenv("DASHSCOPE_API_URL"),
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    temperature=0,
)

# 2. 创建agent
agent = create_agent(
    model=model,
    tools=[calculator, current_time, google_search],
    # verbose=True,
    system_prompt="你是一个 helpful的助手，请根据用户输入给出相应的输出。",
)

# agent.invoke({"input": "What is the meaning of life?"})

def chat(message, history):
    """把 Gradio 的 (message, history) 转换成 agent 需要的 messages 格式"""
    messages = [
        {"role": msg["role"], "content": msg["content"]}
        for msg in history
    ]
    messages.append({"role": "user", "content": message})
    result = agent.invoke({"messages": messages})
    return result["messages"][-1].content


demo = gr.ChatInterface(
    fn=chat,
    title="幼师助手",
    # examples=["今天天气怎么样？"]
)

if __name__ == "__main__":
    demo.launch()





