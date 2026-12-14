import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
# =======================================
# 1. 初始化大模型
# =======================================
client = OpenAI(
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

MODEL = "deepseek-flash"

# =======================================
# 2. 模拟数据库
# =======================================
game_database = {
    "篮球": {
        "description": "篮球比赛",
        "total_players": 12,
        "players_on_field": 5
    },
    "足球": {
        "description": "足球比赛",
        "total_players": 23,
        "players_on_field": 11
    },
    "排球": {
        "description": "室内排球比赛",
        "total_players": 12,
        "players_on_field": 6
    },
    "乒乓": {
        "description": "乒乓球比赛",
        "total_players": 2,
        "players_on_field": 1
    }
}


# =======================================
# 3. 创建工具函数
# =======================================
def query_game_info(game_name: str):
    result = game_database.get(game_name, "游戏不存在")

    if result is None:
        return {
            "success": False,
            "message": "游戏不存在"
        }

    return {
        "success": True,
        "game_name": game_name,
        "description": result["description"],
        "total_players": result["total_players"],
        "players_on_field": result["players_on_field"]
    }


# =======================================
# 4. 使用 JSON Schema 定义工具
# =======================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "query_game_info",
            "description": "查询游戏信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "game_name": {
                        "type": "string",
                        "description": "游戏名称"
                    }
                },
                "required": ["game_name"]
            }
        }
    }
]

# =======================================
# 5. 系统提示词
# =======================================

SYSTEM_PROMPT = """
你是一个能够使用工具解决问题的智能助手。

在解决问题时，你需要遵循以下工作流程:

Thought(思考):分析用户的问题，明确解决问题需要哪些信息，判断当前是否需要调用工具。
Action(行动):如果需要外部信息，就选择合适的工具，并提供正确的参数，执行具体操作。
Observation (观察):
获取工具返回的结果，理解工具返回的信息，判断这些信息是否能够解决当前问题。
根据观察结果，重新进行思考:如果信息不足，继续调用工具;
如果信息已经足够，整理信息并计算最终答案。

工作要求:
1.不要急于一次性输出最终答案。
2.必须先分析问题，再决定是否调用工具。
3.每次工具执行后，都要结合工具结果重新判断。
4.如果当前信息不足，可以多次调用工具。
5.如果已经能够解决问题，就停止调用工具。
6.如果无法完成任务，应明确说明原因，不要编造结果。


最终使用清晰、准确的语言回答用户。
"""

# =======================================
# 6. 初始化上下文
# =======================================

messages= [
    {"role": "system", "content": SYSTEM_PROMPT},
]

# =======================================
# 7. 封装大模型调用函数
# =======================================

def chat_with_llm(user_messages=None):

    if user_messages is not None:
        messages.append({"role": "user", "content": user_messages})

    #调用大模型
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto",
    )

    # 获取模型回复
    assistant_message = response.choices[0].message

    # 转换成普通字典，保存完整的工具调用信息
    assistant_message_dict = assistant_message.model_dump(
        exclude_none=True
    )

    # 将模型回复添加到上下文中
    messages.append(assistant_message_dict)

    return assistant_message;

# =======================================
# 8. 实现工具执行函数
# =======================================

def execute_tool(tool_call):

    # 获取工具调用名称
    tool_name = tool_call.function.name

    # 获取工具调用参数
    arguments = json.loads(tool_call.function.arguments)

    print(f"\n工具名称: {tool_name}")
    print(f"工具参数: {arguments}")

    if tool_name == "query_game_info":
        result = query_game_info(arguments["game_name"])

    else:
        result = {"success": False, "message": "工具不存在" + arguments["game_name"]}

    print(f"工具返回: {result}")

    return result


# =======================================
# 9. 测试对话  测试工具调用
# =======================================

MAX_STEPS = 5

def run_agent(user_query):
    print(f"\n用户问题: {user_query}")
    print("Agent 开始执行")

    for step in range(MAX_STEPS):
        print(f"\nStep {step + 1}")

        message = chat_with_llm(
            user_query if step == 0 else None
        )

        if message.content:
            print(f"助手思考: {message.content}")

        if message.tool_calls:
            print(f"Agent思考: 需要调用工具")

            for tool_call in message.tool_calls:
                try:
                    result = execute_tool(tool_call)

                except Exception as e:
                    result = {"success": False, "message": f"工具执行失败: {str(e)}"}

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result, ensure_ascii=False)
                })

            print("\nAgent思考: 工具调用完成")

            continue

    print("\nAgent: 循环执行已到最大次数，任务停止")


if __name__ == "__main__":

    print("欢迎使用ReAct模式")
    print("输入exit 退出程序")

    while True:
        user_query = input("\n用户输入: ").strip()
        if user_query.lower() == "exit":
            break

        if not user_query:
            continue

        # 重置上下文
        messages[:] = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]

        # 运行代理
        run_agent(user_query)


