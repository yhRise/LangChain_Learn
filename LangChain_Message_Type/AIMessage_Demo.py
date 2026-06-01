from langchain.messages import AIMessage,SystemMessage,HumanMessage
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

# 普通 AI 回复（无工具调用）
ai_msg = [SystemMessage(content="你是一个Python老师"),
          AIMessage(content="推荐菜鸟教程,菜鸟教程是一个编程学习平台,合适初学者学习"),
          HumanMessage(content="我想要学习Python,有什么学习平台推荐?")]

# 包含工具调用的 AI 回复
ai_with_tools = AIMessage(
    content="",  # 工具调用时 content 通常为空
    tool_calls=[
        {
            "name": "get_weather",
            "args": {"city": "杭州"},
            "id": "call_abc123",
            "type": "tool_call",
        }
    ]
)

# print("=== 普通 AI 消息 ===")
# print(f"content: {ai_msg.content}")
# print(f"tool_calls: {ai_msg.tool_calls}")   # []
#
# print("\n=== 含工具调用的 AI 消息 ===")
# print(f"content: {ai_with_tools.content}")
# print(f"tool_calls: {ai_with_tools.tool_calls}")
# [{'name': 'get_weather', 'args': {'city': '杭州'}, ...}]

model = init_chat_model("deepseek:deepseek-v4-flash", temperature=0)
response = model.invoke(ai_msg)
print(f"内容: {response.content}")
print(f"消息ID: {response.id}")
print(f"模型名: {response.response_metadata.get('model_name')}")
print(f"完成原因: {response.response_metadata.get('finish_reason')}")

if response.usage_metadata:
    print(f"输入 tokens: {response.usage_metadata.get('input_tokens')}")
    print(f"输出 tokens: {response.usage_metadata.get('output_tokens')}")
    print(f"总计 tokens: {response.usage_metadata.get('total_tokens')}")