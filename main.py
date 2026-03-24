from openai import OpenAI
from weather_tool import get_weather

def weather_agent(description) -> str:
    
    if "weather" in description or "temperature" in description:
        
        city = description.split("in")[-1].strip()
        
        result = get_weather(city)
        
        return result
    
    else:
        return  "I can help you check the weather. Ask something like 'weather in Dehradun'."


while True:
    
    user = input("You: ")
    
    if user.lower() == "exit":
        break

    answer = weather_agent(user)
    
    print("Agent:", answer)

