from deepseek_tokenizer import ds_token

text = "我有一只donkey"

token_ids = ds_token.encode(text)

token_count = len(token_ids)

# print(f"id: {token_ids}")
# print(f"text: {text}")
# print(f"count: {token_count}")

list = [
    {"id": 1, "name": "张三", "role": "system", "content": "系统给机器人的提示词"},
    {"id": 2, "name": "李四", "role": "user", "content": "用户的问题或提示"},
    {"id": 3, "name": "王五", "role": "user", "content": "用户的问题或提示"},
    {"id": 4, "name": "赵六", "role": "user", "content": "用户的问题或提示"},
    {"id": 5, "name": "孙七", "role": "system", "content": "系统给机器人的提示词"},
    {"id": 6, "name": "周八", "role": "user", "content": "用户的问题或提示"},
    {"id": 7, "name": "吴九", "role": "user", "content": "用户的问题或提示"},
    {"id": 8, "name": "郑十", "role": "system", "content": "系统给机器人的提示词"},
    {"id": 9, "name": "王十", "role": "user", "content": "用户的问题或提示"},
]
# index = 3
# print(list[-index:])

def sliding_window(messages, k):
    # 获取系统消息
    system_messages = [
        message
        for message in messages
        if message["role"] == "system"
    ]
    # 获取对话消息
    conversation = [
        message
        for message in messages
        if message["role"] != "system"
    ][-k:]

    # 保留K条消息
    # recent_message = conversation[-k:]

    return system_messages + conversation

# print(sliding_window(list, 2))


# 根据token 数量来计算

def count_tokens(messages):
    # return sum([len(ds_token.encode(message["content"])) for message in messages])
    return len(ds_token.encode(messages))


def sliding_window_token(messages, max_token):
    """
    按token数量保留最近的对话历史
    保留 system Prompt, 并优先保留最新消息
    :param messages:
    :param max_token:
    :return:
    """

    if not messages:
        return []
    # 找出system
    system_message = [
        message
        for message in messages
        if message["role"] == "system"
    ]

    other = [
        message
        for message in messages
        if message["role"] != "system"
    ]
    print(system_message)
    system_token = sum(
        count_tokens(message["content"])
        for message in system_message
    )
    print(system_token)

    # 计算剩余的token数量
    remaining_tokens = max_token - system_token

    if remaining_tokens <= 0:
        return ValueError("max_token is too small")

sliding_window_token(list, 10)
