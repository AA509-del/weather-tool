import requests
import os
from dotenv import load_dotenv

load_dotenv()
def get_real_weather(city:str,api_key:str,timeout=5):
    url="https://api.seniverse.com/v3/weather/now.json"
    params={"key":api_key,
            "location":city,
            "language":"zh-Hans",
            "unit":"c"}
    try:
        r=requests.get(url,params=params,timeout=timeout)
        r.raise_for_status()
        data=r.json()
        if "results" not in data:
            return {"API返回异常":data}
        result=data.get("results",[])[0]
        city=result.get("location",{}).get("name","")
        weather_text=result["now"]["text"]
        temperature=result["now"]["temperature"]
        last_update=result["last_update"]
        return {
            "城市":city,
            "天气":weather_text,
            "温度":temperature,
            "更新时间":last_update.replace('T', ' ').split('+')[0]
        }
    except requests.Timeout:
        print(f"请求超时（超时：{timeout}秒）")
        return None
    except requests.HTTPError as e:
        print(f"HTTP 失败：{e},状态码：{r.status_code}")
        return None
    except requests.RequestException as e:
        print(f"请求失败：{e}")
        return None
if __name__ =="__main__":
    api_key=os.getenv("SENIVERSE_KEY")
    if not api_key:
        print("请现在.env文件中配置SENIVERSE_KEY")
        exit(1)

    print("******实时天气查询工具******")
    city_input=input("请输入你要查询的城市名：").strip()
    if not city_input:
        print("城市不能为空！")
    else:
        weather_inf=get_real_weather(city_input,api_key)
        print("======查询结果======")
        print(weather_inf)

