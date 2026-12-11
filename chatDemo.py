# 第一部分 调用大模型接口

# 使用openAI 官方DSK , 通过统一的接口规范访问 DeepSeek等兼容模型
# pip install openai


# 第二部分 理解接口参数

# 掌握 model，mesage, syatem, temperature 和 stream 等概念， 能够控制模型的输入和输出

# 第三部分 实现工具调用

# 让模型根据用户的需求选择合适的工具 由python 程序真正执行工具

# 第四部分 实现Agent运行循环

# 让模型更具每一步的执行结果，决定继续调用工具还是执行结束

# 第五部分 管理短期记忆和会话

# 保存必要的对话历史，让模型能够理解上下文，并支持多轮交互


# Please install OpenAI SDK first: `pip3 install openai`
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    # api_key=os.environ.get('DEEPSEEK_API_KEY'),
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

def get_weather(location: str) -> str:
    """获取天气信息"""
    weatherMap = {
        "北京": "晴天",
        "Shanghai": "阴天",
        "Guangzhou": "多云",
        "Shenzhen": "雨天",
    }
    return weatherMap.get(location, "未知")

tool_map = {
    "get_weather": get_weather,
}
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "获取某个城市的天气信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "城市名称",
                    }
                },
                "required": ["location"],
            },
        },
    }
]

def send_message(message):
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=message,
        temperature=0.7,
        # stream=True,
        tools=tools,
        tool_choice="auto",
    )
    return response.choices[0].message

messages = [{"role": "user", "content": "北京的天气如何"}]
print(f"用户: {messages[0]['content']}")

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "你是一个智能的助手。用中文回答，除非用户有需求指定语言回答。简单回答即可，减少token使用。"},
        # {"role": "user", "content": "你好，这是个什么助手，有什么功能"},
    ],
    temperature=0.7,  # 温度参数，控制模型的随机性 越高越随机，默认值为1
    stream=True,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

while True:
    message = send_message(messages)
    messages.append(message)
    print(f"模型: {messages}")

    if not message.tool_calls:
        print(f"模型: {message.content}")
        break
    for tool_call in message.tool_calls:
        name = tool_call.function.name
        args = json.loads(tool_call.function.arguments) # arguments is a JSON string

        print(f"工具调用: {name} {args}")

        func = tool_map.get(name)
        if func is None:
            result = f"工具 {name} 未找到"
        else:
            result = func(**args)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": str(result)
        })



