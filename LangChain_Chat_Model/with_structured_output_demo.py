
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

from dotenv import load_dotenv
import os

load_dotenv()


print(os.getenv("DEEPSEEK_API_KEY"))


class Person(BaseModel):
    """从文本中提取的人物信息"""
    name: str = Field(description="姓名")
    age: int = Field(description="年龄")
    occupation:str = Field(description="职业")
    skills: list[str] = Field(description="技能")



if __name__ == "__main__":
    model = init_chat_model("deepseek:deepseek-v4-flash",temperature=0)

    model_structured = model.with_structured_output(Person)

    res = model_structured.invoke("张三今年28岁，是一名全栈工程师，精通 Python、React 和 Docker")

    print(res)