from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from dotenv import load_dotenv
load_dotenv()


class WeatherData(BaseModel):
    """查询指定城市的天气情况"""
    city:str = Field(description="城市名称，如 杭州、北京")
    unit:str = Field(
        default="celsius",
        description="温度单位，celsius（摄氏度）或 fahrenheit（华氏度）"
    )

class CalculatorInput(BaseModel):
    """执行数学计算"""
    expression:str = Field(
        description="要计算的数学表达式，如 '(3 + 5) * 2'"
    )


if __name__ == '__main__':
    model = init_chat_model(model="deepseek:deepseek-v4-flash", temperature=0)

    c_model_bind_tools = model.bind_tools([WeatherData, CalculatorInput])
    result = c_model_bind_tools.invoke("北京今天多少度？顺便帮我算一下 123 * 456")

    print(result)
    print(f"模型请求了 {len(result.tool_calls)} 个工具调用：")
    for tc in result.tool_calls:
        print(f"  {tc['name']}({tc['args']})")


    for k,v in result.dict().items():
        print(f"{k}: {v}")