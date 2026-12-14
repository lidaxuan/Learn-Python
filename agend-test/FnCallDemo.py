from openai import OpenAI
import datetime
import json
import os
from dotenv import load_dotenv

load_dotenv()


def get_datetime(query_type: str):
    now = datetime.datetime.now()
    week_map = {
        0: "星期一",
        1: "星期二",
        2: "星期三",
        3: "星期四",
        4: "星期五",
        5: "星期六",
        6: "星期日",
    }
    if query_type == "date":
        return f"当前日期是：{now.strftime('%Y-%m-%d')}"
    elif query_type == "time":
        return f"当前时间是：{now.strftime('%H:%M:%S')}"
    elif query_type == "week":
        return f"当前星期是：{week_map[now.weekday()]}"
    elif query_type == "all":
        return f"当前日期是：{now.strftime('%Y-%m-%d')}\n当前时间是：{now.strftime('%H:%M:%S')}\n当前星期是：{week_map[now.weekday()]}"
    else:
        return "无效的查询类型"

def eat_food(weekday: str):
    foodMap = {
        "星期一": "大饼",
        "星期二": "米饭",
        "星期三": "炒菜",
        "星期四": "宫保鸡丁",
        "星期五": "清蒸鱼",
        "星期六": "红烧肉",
        "星期日": "火锅"
    }
    # 模型可能传 "周六" 也可能传 "星期六"，统一成 "星期X"
    if weekday.startswith("周"):
        weekday = "星期" + weekday[1:]
    return f"今天吃：{foodMap[weekday]}"


function_map = {
    "get_datetime": get_datetime,
    "eat_food": eat_food
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_datetime",
            "description": "获取当前日期、时间或星期",
            "parameters": {
                "type": "object",
                "properties": {
                    "query_type": {
                        "type": "string",
                        "enum": ["date", "time", "week", "all"],
                        "description": "查询类型，可选值有：date、time、week、all"
                    }
                },
                "required": ["query_type"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "eat_food",
            "description": "获取今天吃的食物",
            "parameters": {
                "type": "object",
                "properties": {
                    "weekday": {
                        "type": "string",
                        "enum": ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"],
                        "description": "星期几"
                    }
                },
                "required": ["weekday"]
            }
        }
    }
]

client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url=os.getenv("DASHSCOPE_API_URL")
)

def chat_with_tools(user_input):
    messages = [{"role": "user", "content": user_input}]

    # 真正的循环：模型要工具就执行并回传结果，直到它不再要工具
    while True:
        resp = client.chat.completions.create(
            model=os.getenv("DASHSCOPE_API_MODEL"),
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )

        resp_msg = resp.choices[0].message

        # 没有工具调用 = 模型给出了最终回答，退出循环
        if not resp_msg.tool_calls:
            print("最终响应:", resp_msg.content)
            break

        # 把模型这一轮的"我要调工具"放回对话历史
        messages.append(resp_msg)

        for tool_call in resp_msg.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)
            print("函数名称:", function_name)
            print("函数参数:", function_args)
            func = function_map.get(function_name)
            tool_result = func(**function_args)
            print("工具结果:", tool_result)

            # 工具结果必须以 role="tool" 放回对话，并带上对应的 tool_call_id
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(tool_result),
            })


if __name__ == "__main__":
    user_input = input("请输入你的问题: ")
    chat_with_tools(user_input)




# 函数名称】{func_name}
# 【核心用途】一句话描述函数功能与输出结果
# 【适用场景】
# 1.场景1:{具体用户请求/业务条件}2.场景2:{具体用户请求/业务条件}
# 3.场景N:{...}
# 【禁忌场景】
# 1.禁止在{场景}下调用本函数
# 2.用户仅闲聊、提问常识、抒发情绪时，禁止调用
# 3.缺少必填参数、参数格式非法时，禁止调用4.上一轮已执行本函数且结果有效，禁止重复调用
# 【入参说明】
# 参数1(类型，必填/选填):参数含义+格式/取值要求+示例
# 参数2(类型，必填/选填):参数含义+格式/取值要求+示例
# 【调用要求】
# 严格按照参数格式传参，不得篡改参数名
# 调用成功后，直接使用函数返回结果回复用户，不二次追问