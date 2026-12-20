# 🌤️ WeatherFlow

\<p align="center">   \<strong>A Simple Real-Time Weather Application\</strong> \</p>

WeatherFlow is a lightweight weather web application built with **Python and Flask**. It allows users to search for cities around the world and retrieve real-time weather information through the WeatherAPI.

With a clean and simple interface, users can easily explore current weather conditions, temperature, and other useful location details.

## ✨ Features

- 🌍 Search for cities around the world.
- 🌡️ Display current temperature in Celsius.
- 🤔 Show feels-like temperature.
- 🌦️ Display current weather conditions.
- 🖼️ Show dynamic weather icons.
- 📍 Display country, region, and city information.
- ⚠️ Validate user input and handle invalid city searches.
- 🔤 Accept English letters and spaces for city names.

## 🛠️ Built With

| Technology | Purpose                           |
| ---------- | --------------------------------- |
| Python     | Core programming language         |
| Flask      | Backend web framework             |
| Requests   | HTTP requests and API integration |
| HTML5      | Web page structure                |
| CSS3       | User interface styling            |
| WeatherAPI | Real-time weather data            |

## 📸 Application Overview

WeatherFlow provides a straightforward interface where users can enter a city name and instantly retrieve its current weather information.

The results include:

- Country and region
- City name
- Current temperature
- Feels-like temperature
- Weather condition and icon

## 📂 Project Structure

```text
WeatherFlow/
│
├── app.py
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run WeatherFlow locally.

### 1. Clone the repository

```bash
git clone https://github.com/mohammadkheybarian/WeatherFlow.git
```

### 2. Navigate to the project directory

```bash
cd WeatherFlow
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure your API key

WeatherFlow uses [WeatherAPI](https://www.weatherapi.com/) to retrieve weather information.

- Create an account on WeatherAPI.
- Get your API key.
- Add your API key to the application configuration.

**Note:** Keep your API key private and never commit real credentials to a public repository.

### 7. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🔌 API Integration

WeatherFlow uses the WeatherAPI Current Weather endpoint:

`https://api.weatherapi.com/v1/current.json`

The application sends a city query to the API and processes the returned JSON response to extract relevant weather information.

Learn more: [WeatherAPI Documentation](https://www.weatherapi.com/docs/)

## 🚀 Future Improvements

Some ideas for future development:

- Add multi-day weather forecasts.
- Improve responsive design for mobile devices.
- Add support for more languages.
- Display additional weather metrics.
- Improve error handling and API request management.

## 👨‍💻 Author

**Mohammad Kheybarian**

- GitHub: [@mohammadkheybarian](https://github.com/mohammadkheybarian)
- Repository: [WeatherFlow](https://github.com/mohammadkheybarian/WeatherFlow)

---

\<p align="center">
&#x20; Made with ❤️ using Python and Flask
\</p>
