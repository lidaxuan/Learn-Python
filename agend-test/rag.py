import re
text = '''今天（12月12日），塞尔维亚总统候选人、社会党主席、看守政府内务部长达契奇宣布，鉴于巴里奇军工厂爆炸事故造成严重人员伤亡，取消所有总统选举竞选活动。他呼吁塞尔维亚民众放下分歧、加强团结，共同帮助受灾居民。塞尔维亚总统选举定于12月27日举行。
目前，贝尔格莱德市长已下令将贝尔格莱德会展中心设为受灾居民安置点，并调动全市可用资源开展救灾工作。塞尔维亚政府今天将召开紧急会议，讨论相关应对措施。
欧盟委员会主席冯德莱恩当天就爆炸事故表示哀悼，并表示欧洲愿向塞尔维亚提供一切必要援助。'''

sentence = re.split(r'([。！？])', text)

def split_by_fixed_char_count(text, chunk_size):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]


def chunk_sentence(text, chunk_size):
    chunks = split_by_fixed_char_count(text, chunk_size)
    for i, chunk in enumerate(chunks):
        print(f"块{i+1}: {len(chunk)}: {chunk}")

    print("-"*50)



import os
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np
load_dotenv()

client = OpenAI(
    # 各地域的API Key不同。获取API Key：https://help.aliyun.com/zh/model-studio/get-api-key
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    # base_url 统一从环境变量读取，避免占位符未替换导致 400
    base_url=os.getenv("DASHSCOPE_API_URL"),
)

resp = client.embeddings.create(
    model="qwen3.7-text-embedding",
    input=["喜欢，以后还来这里买"],
    dimensions=256
)
print(f"向量维度: {len(resp.data[0].embedding)}")

def get_embedding(text: str):
    return client.embeddings.create(
        model="qwen3.7-text-embedding",
        input=[text],
        dimensions=256
    ).data[0].embedding


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


emb1=get_embedding("我跑得很快，撞在了门上。")
emb2= get_embedding("python的应用场景很多")
emb3=get_embedding("我跑得太快了，被门撞了。")
emb4 = get_embedding("python开发")

print(cosine_similarity(emb1, emb2))
print(cosine_similarity(emb1, emb3))
print(cosine_similarity(emb2, emb4))
print(cosine_similarity(emb3, emb4))

# if __name__ == "__main__":
    # chunk_sentence(text, 10)
