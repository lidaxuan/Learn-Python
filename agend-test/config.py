
import os
from openai import AsyncOpenAI
import json
from dotenv import load_dotenv
# from openai import OpenAI
load_dotenv()
# from agents.models import openai_provider

from agents import (
    set_default_openai_client,
    set_default_openai_api,
    set_tracing_disabled
)

client = AsyncOpenAI(
#     api_key=os.getenv("DEEPSEEK_API_KEY"),
#     base_url=os.getenv("DEEPSEEK_API_URL"),
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url=os.getenv("DASHSCOPE_API_URL"),
)
# 设置默认客户端
set_default_openai_client(client)
# 使用chat completion 兼容接口
set_default_openai_api("chat_completions")
# 关闭默认追踪 可以记录Agent执行过程 调试时非常有用
set_tracing_disabled(True)
