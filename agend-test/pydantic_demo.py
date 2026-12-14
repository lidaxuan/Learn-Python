from pydantic import BaseModel,Field
from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv

load_dotenv()


# 定义输出结构class"""情感分析结果”""
class SentimentAnalysis (BaseModel) :
    sentiment: str = Field(description="情感倾向: positive/negative/neutral")
    confidence: float = Field(description="置信度,0-1之间")
    keywords: list[str] = Field(description="关键词列表")


model = init_chat_model(
    os.getenv("DASHSCOPE_API_MODEL"),
    model_provider="openai",
    base_url=os.getenv("DASHSCOPE_API_URL"),
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    temperature=0,
)

# v1.0: 使用 with_structured_outputstructured_model
structured_model = model.with_structured_output (SentimentAnalysis)
# 调用

text = "这个课程内容很实用，学到了很多知识，强烈推荐!"
result = structured_model.invoke(
    f"分析以下文本的情感:\n{text})"
)

print(f"类型:{type(result)}")

print(f"情感:{result.sentiment}")
print(f"置信度:{result.confidence}")
print(f"关键词:{result.keywords}")