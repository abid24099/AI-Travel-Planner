# 🌍 AI Travel Planner

## Project Description

AI Travel Planner is an intelligent travel assistance application developed to help users plan trips easily. The application combines Artificial Intelligence, APIs, and an interactive Streamlit interface to provide destination recommendations, budget planning, weather information, and AI-based travel assistance.

The project focuses on Pakistani tourist destinations and helps users make better travel decisions by providing useful travel information in one place.

---

## Features

### 🏠 Destination Selection

* Select popular travel destinations from Pakistan.
* View destination-based travel information.

### 🏨 Hotels & Attractions Recommendation

* Generate hotel recommendations according to selected destinations.
* Provide tourist attraction suggestions.
* Display useful information about places to visit.

### 💰 Smart Budget Planner

* Calculate estimated trip expenses.
* Includes:

  * Hotel costs
  * Food expenses
  * Transportation
  * Activities
  * Miscellaneous expenses
* Compare estimated cost with available budget.
* Inform users if the plan is within budget or exceeds the budget.

### 🌤 Weather Forecast

* Provides live weather information using OpenWeather API.
* Displays:

  * Temperature
  * Humidity
  * Weather condition

### 🤖 AI Travel Assistant

* AI chatbot for travel-related queries.
* Provides travel guidance and suggestions.

---

## Technologies Used

| Technology       | Purpose                        |
| ---------------- | ------------------------------ |
| Python           | Core programming language      |
| Streamlit        | User interface development     |
| Ollama (Qwen2.5) | AI recommendations and chatbot |
| OpenWeather API  | Live weather information       |
| Requests         | API communication              |
| python-dotenv    | Secure API key management      |

---

## Project Structure

```
AI_Travel_Planner/

│
├── app.py
├── README.md
├── requirements.txt
├── Project_Report.docx
│
├── pages/
│   ├── 1_🏠_Home.py
│   ├── 2_🏨_Hotels_Attractions.py
│   ├── 3_💰_Budget.py
│   ├── 4_🤖_Chatbot.py
│   └── 5_🌤_Weather.py
│
└── utils/
    ├── weather.py
    ├── budget.py
    ├── ollama_chat.py
    ├── sidebar.py
    └── style.py
```

---

## Installation & Setup

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables

Create a file named:

```
.env
```

Add your OpenWeather API key:

```
OPENWEATHER_API_KEY=your_api_key_here
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

## AI Model Setup

Install Ollama and download the required model:

```bash
ollama pull qwen2.5:1.5b
```

Run Ollama before using AI features.

---

## Results

The AI Travel Planner successfully provides users with an integrated travel planning experience. It helps users explore destinations, estimate trip costs, check weather conditions, and get AI-powered travel assistance.

---

## Future Improvements

Possible future enhancements include:

* Real-time hotel booking
* Flight booking integration
* User accounts
* Saved trips
* Mobile application version
* Personalized AI recommendations

---

## Author

AI Travel Planner Project
