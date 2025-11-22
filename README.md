# 🌍 Tourism AI Agent

A multi-agent AI system that helps you plan trips by providing weather forecasts and tourist attraction suggestions. Built with Python and Streamlit.

## 🚀 Features

- **Interactive Chat Interface**: A user-friendly web interface built with Streamlit.
- **Multi-Agent Architecture**:
  - **Parent Agent**: Orchestrates the conversation and understands user intent.
  - **Weather Agent**: Fetches real-time weather data using Open-Meteo API.
  - **Places Agent**: Finds tourist attractions using Overpass API (OpenStreetMap).
- **Natural Language Understanding**: Ask questions naturally like "Plan a trip to Paris" or "Weather in Tokyo".

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone <your-repo-url>
    cd "Tourism AI agent"
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The app will open in your default web browser. You can then chat with the agent!

## 📂 Project Structure

- `app.py`: The main Streamlit web application.
- `main.py`: Legacy command-line interface.
- `agents/`: Contains the agent logic (`parent_agent.py`, `weather_agent.py`, `places_agent.py`).
- `tools/`: Contains API tools for geocoding, weather, and places.
- `requirements.txt`: List of Python dependencies.

## 🤖 Example Queries

- "I want to go to Bangalore."
- "What is the weather in London?"
- "Show me places to visit in New York."
- "Plan a trip to Dubai."

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
