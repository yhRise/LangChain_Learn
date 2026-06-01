

import os
from dotenv import load_dotenv

from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import ChatPromptTemplate


if __name__ == "__main__":
    #加载项目配置环境变量:
    load_dotenv()

    #获取配置的 deepseek API Key
    deepseek_api_key: str | None = os.getenv("DEEPSEEK_API_KEY")
    if not deepseek_api_key:
        raise Exception("DEEPSEEK_API_KEY not set")

    model = ChatDeepSeek(api_key=deepseek_api_key,model="deepseek-v4-pro",temperature=0,max_tokens=None,timeout=None,max_retries = 2)

    prompt = ChatPromptTemplate.from_template(
        "请详细解释：{topic}"
    )

    chain = prompt | model

    res = chain.invoke({
        "topic": "Transformer"
    })
    print(res.content)



