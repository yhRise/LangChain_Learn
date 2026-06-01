from langchain.chat_models import init_chat_model


# 直接传入 JSON Schema
json_schema = {
    "title": "SentimentAnalysis",
    "description": "情感分析结果",
    "type": "object",
    "properties": {
        "sentiment": {
            "type": "string",
            "enum": ["positive", "negative", "neutral"],
            "description": "情感倾向"
        },
        "confidence": {
            "type": "number",
            "description": "置信度，0~1"
        },
        "keywords": {
            "type": "array",
            "items": {"type": "string"},
            "description": "关键情感词"
        }
    },
    "required": ["sentiment", "confidence"]
}

if __name__ == '__main__':
    model = init_chat_model("deepseek:deepseek-v4-flash",temperature=0)

    model_structured = model.with_structured_output(json_schema)

    res = model_structured.invoke("菜鸟教程 RUNOOB 真的太棒了，强烈推荐给所有编程新手！")
    print(res)