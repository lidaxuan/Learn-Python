

"""
实战项目：智能文案生成

功能：
1. 根据给定的标题和内容，生成相应的文章。
2. 批量生成
3. 自动评分
4. 导出文件

"""

import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import json
from datetime import datetime
from typing import List, Literal
from pydantic import BaseModel, Field

load_dotenv()


class CopyWritingScore(BaseModel):
    "创意， 清晰， 吸引，综合评分， 简短"
    clarity: float = Field(description="清晰： 1-10")
    attractiveness: float = Field(description="吸引： 1-10")
    creativity: float = Field(description="创意： 1-10")
    comprehensibility: float = Field(description="综合评分： 1-10")
    conciseness: float = Field(description="简短： 1-10")

class CopyWriting(BaseModel):
    content: str = Field(description="内容")
    score: CopyWritingScore = Field(description="评分")

class CopyWritingBatch(BaseModel):
    copies: List[CopyWriting] = Field(description="文章列表")

class SmartCopywriting:
    """智能文案生成"""

    def __init__(self):
        self.model = init_chat_model(
            os.getenv("DASHSCOPE_API_MODEL"),
            model_provider="openai",
            base_url=os.getenv("DASHSCOPE_API_URL"),
            api_key=os.getenv("DASHSCOPE_API_KEY"),
            temperature=0,
        )

        self.structured_model = self.model.with_structured_output(CopyWritingBatch)

    def generate(
            self,
            product: str,
            copy_type: Literal["广告", "新闻", "博客", "社交媒体", "电子邮件", "产品说明", "用户手册", "技术文档", "数据报告", "市场分析"],
            style: Literal["正式", "非正式", "专业", "非专业", "严肃", "幽默"],
            count: int = 3
        ) -> list[CopyWriting]:
            """
                生成文案
                args:
                    product: str = 产品名称
                    copy_type: str = 文案类型
                    style: str = 文案风格
                    count: int = 3 = 生成数量
                    return: list[CopyWriting] = 文案列表(带评分)
            """

            prompt = f"""
                你是一个专业的文案撰写专家。
                
                    任务:为以下产品创作{copy_type}文案
                产品信息:
                {product}
                要求:
                    文案类型:{copy_type}
                    文案风格:{style}
                    生成数量:{count}个不同版本
                    每个文案都要有创意，不要重复
                    为每个文案打分并给出评语
            
                输出:
                请输出{count}个文案，每个文案包含内容和评分。
                """

            result = self.structured_model.invoke(prompt)
            return result.copies

    def export_to_file(self, copies: list[CopyWriting], file_name: str = None):
        """导出文件"""
        if file_name is None:
            file_name = f"copies_{datetime.now().strftime('%Y%m%d%H%M%S')}.json"

        data = {
            "generated_at": f"copywriting_{datetime.now().strftime('%Y%m%d%H%M%S')}.json",
            "copies": [
                {"content": c.content, "score": {
                    "clarity": c.score.clarity,
                    "attractiveness": c.score.attractiveness,
                    "creativity": c.score.creativity,
                    "comprehensibility": c.score.comprehensibility,
                    "conciseness": c.score.conciseness
                }}
                for c in copies
            ]
        }

        with open(file_name, "w", encoding="utf-8") as f:
            f.write(json.dumps(data, ensure_ascii=False, indent=4))

        print(f"文件已保存到 {file_name}")
        return file_name


def main():
    print("Hello World")
    smart_copywriting = SmartCopywriting()
    # copies = smart_copywriting.generate(
    #     product="Agend",
    #     copy_type="社交媒体",
    #     style="正式",
    #     count=3
    # )
    # # smart_copywriting.export_to_file(copies, "copies.json")
    #
    # for i, copy in enumerate(copies, 1):
    #     print(f"Copy {i}:")
    #     print(f"Content: {copy.content}")
    #     print(f"Score: {copy.score}")
    #     print()


    copies = smart_copywriting.generate(
        product="眼镜",
        copy_type="广告",
        style="专业",
        count=1
    )

    print(f"Content: {copies[0].content}")
    print(f"Score: {copies[0].score}")


if __name__ == "__main__":
    main()
