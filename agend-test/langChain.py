import os

import requests
from langchain_openai import ChatOpenAI
from langchain_agents import AgentExecutor, create_openai_tools_agent
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv
from openai.resources.beta.threads import messages

from python.demo.chatDemo import response

load_dotenv()



# 1. 全局配置 大模型 业务系统鉴权
LLM_API_KEY = "your_api_key"
LLM_API_BASE = "your_api_base"
LLM_API_TYPE = "openai"
LLM_API_MODEL_NAME = "deepseek-flash"

# 内部业务鉴权
BUSINESS_TOKEN = "your_business_token"
HEADERS = {
    "Authorization": f"Bearer {BUSINESS_TOKEN}",
    "Content-Type": "application/json"
}

# 模拟内部企业接口地址
CRM_BASE_URL = "your_crm_base_url"
ENDPOINT_URL = "your_endpoint_url"

# 初始化大模型
llm = ChatOpenAI(
    api_key=LLM_API_KEY,
    base_url=LLM_API_BASE,
    model=LLM_API_MODEL_NAME,
    # model_name=LLM_API_MODEL_NAME,
    temperature=0.7, # 温度参数 根据业务走
    timeout=20
)

@tool
def crm_query_customer(customer_name: str = "", customer_id: str = ""):
    """
    CRM 客户查询工具
    使用场景：查询客户信息、根据姓名、客户ID查找

    参数：
        customer_name: 客户姓名
        customer_id: 客户ID
    """
    try:
        params = {}
        if customer_name:
            params["customer_name"] = customer_name
        if customer_id:
            params["customer_id"] = customer_id

        url = f"{CRM_BASE_URL}/customer/query"
        headers = HEADERS
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if not data.get("data"):
            return {"error": "未找到客户信息"}
        response = data.get("data")
        return data
    except Exception as e:
        return f"Error: {e}"



class SmartTranslator:
    def __init__(self):
        self.model = model = init_chat_model(
            os.getenv("DASHSCOPE_API_MODEL"),
            model_provider="openai",
            base_url=os.getenv("DASHSCOPE_API_URL"),
            api_key=os.getenv("DASHSCOPE_API_KEY"),

            temperature=0.7,
            timeout=20
        )

    def translate(self, text, target_language):
        """
        翻译文本
        参数：
            text: 待翻译的文本
            target_language: 目标语言
        """

        system_prompt = f"""
            你是一个专业的语言翻译助手
            任务：
                1. 将输入的文本翻译成目标语言
                2. 确保翻译的准确性
                3. 确保翻译的流畅性
                4. 使用{target_language} 风格
            
            输入：
                text: 待翻译的文本
                target_language: 目标语言
            输出：
                【原语言】：xxx
                【翻译】：xxx
                
            """
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"【原语言】：{text}【翻译】：")
        ]

        response = self.model.invoke(messages)
        return response

def main():
    translator = SmartTranslator()
    response = translator.translate("Hello, how are you?", "Spanish")
    print(response)
