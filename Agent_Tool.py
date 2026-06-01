from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()


@tool
def get_weather(city: str) -> str:
    """
        查询指定城市的天气情况
    :param city: 城市名称
    :return: 指定城市的天气信息
    """
    weather_data = {
        "杭州": "晴，25°C，湿度 60%",
        "北京": "多云，18°C，湿度 45%",
        "上海": "小雨，22°C，湿度 80%",
    }
    return weather_data.get(city,f"未找到 {city} 的天气数据")

