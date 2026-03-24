# Weather AI Agent 🌤️

A simple Python-based AI agent that fetches real-time weather information using the OpenWeather API.
The agent takes a natural language query from the user and returns weather details like temperature, humidity, and conditions.

---

## 🚀 Features

* Get real-time weather information
* Supports queries like:

  * `weather in Delhi`
  * `temperature in Mumbai`
* Displays:

  * Temperature
  * Humidity
  * Weather description
  * Wind speed
* Handles invalid city inputs

---

## 🛠️ Tech Stack

* Python
* OpenWeather API
* Requests library
* python-dotenv
* Git & GitHub

---

## 📁 Project Structure

```
WeatherAIAgent/
│
├── main.py             # Main AI agent logic
├── weather_tool.py     # Weather API integration
├── .env                # API keys (not uploaded to GitHub)
├── .gitignore          # Files ignored by Git
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

## ⚙️ Installation

1. Clone the repository

```
git clone https://github.com/your-username/weather-ai-agent.git
```

2. Move into the project folder

```
cd weather-ai-agent
```

3. Install dependencies

```
pip install -r requirements.txt
```

---

## 🔑 Setup Environment Variables

Create a `.env` file and add your API key from OpenWeatherMap:

```
OPENWEATHER_API_KEY=your_api_key_here
```

---

## ▶️ Running the Project

Run the agent using:

```
python main.py
```

Example:

```
You: weather in Delhi
Agent: The weather in Delhi is clear sky.
Temperature: 30°C
Humidity: 60%
Wind Speed: 3 m/s
```

---

## 📌 Future Improvements

* Natural language understanding for more flexible queries
* Multi-tool AI agent (calculator + weather + search)
* Integration with LLMs for smarter responses
* Web interface using Flask or Streamlit

---

## 👨‍💻 Author

Developed by **Akshat** as part of learning Agentic AI and Python-based AI systems.

---

## ⭐ If you found this project useful, consider giving it a star!
