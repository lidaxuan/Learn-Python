import datetime
import os
import json
from threading import serialize_iterator

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_core import messages
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from requests import sessions


class MemoryManager:
    """记忆管理器"""

    def __init__(self, storage_file: str = "message.json"):
        self.storage_file = storage_file
        self.messages = []

    def save_conversation(self, session_id: str, messages: list):
        """保存对话"""
        data = self._load_data()

        serialize_message = []

        for msg in messages:
            serialize_message.append({
                "type": msg["type"],
                "content": msg["content"],
                "timestamp": datetime.datetime.now().isoformat(),
            })

        data[session_id] = {
            "messages": serialize_message,
            "updated_at": datetime.datetime.now().isoformat(),

        }

        with open(self.storage_file, "w", "utf-8") as f:
            # ensure_ascii False 是什么意思： 确保ascii编码，即不将中文转义为ascii码
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_conversation(self, session_id: str) -> list:
        """从文件加载对话"""
        data = self._load_data();

        if session_id not in data:
            return []

        messages = []
        for msg in data[session_id]["messages"]:
            if msg["type"] == "human":
                messages.append(HumanMessage(content=msg["content"]))
            elif msg["type"] == "ai":
                messages.append(AIMessage(content=msg["content"]))
            elif msg["type"] == "tool":
                messages.append(ToolMessage(content=msg["content"]))

    def _load_data(self):
        """从文件加载数据"""
        if not os.path.exists(self.storage_file):
            return {}
        try:
            with open(self.storage_file, "r", "utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
            return {}

    def list_sessions(self) -> list:
        """列出所有会话"""
        data = self._load_data()
        return list(data.keys())

@tool
def create_time_tool():
    """创建时间工具"""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

model = init_chat_model(
    os.getenv("DASHSCOPE_API_MODEL"), # 模型名称
    model_provider="openai", # 参数的意思是： 使用 openai 的模型
    base_url=os.getenv("DASHSCOPE_API_URL"), # 模型地址
    api_key=os.getenv("DASHSCOPE_API_KEY"), # 模型密钥
)

agent = create_agent(
    model,
    [create_time_tool],
    # memory=MemoryManager(),
    system_prompt="你是一个对话助手能记住之前用户的对话"
)

def main():
    memory = MemoryManager()

    sessions = memory.list_sessions()

    if sessions:
        print("没有找到会话.")
        session_id = input("请输入会话ID: ").strip()
        return
    else:
        session_id = input("请输入新会话ID: ").strip()

    messages = memory.load_conversation(session_id)

    if  messages:
        for msg in messages:
            print(msg)

    else:
        print("没有找到会话.")


if __name__ == "__main__":
    main()

