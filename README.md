# 🌤️ WeatherFlow

**A Simple Real-Time Weather Application**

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

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Backend web framework |
| Requests | HTTP requests and API integration |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| WeatherAPI | Real-time weather data |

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

### 6. Configure your WeatherAPI Key

WeatherFlow uses [WeatherAPI](https://www.weatherapi.com/) to retrieve real-time weather information.

To get started:

1. Visit [WeatherAPI](https://www.weatherapi.com/) and create an account.
2. Get your personal API key.
3. Open `app.py`.
4. Find the following line:

```python
params = {"key": "WRITE YOUR API HERE", "q": city}
```

5. Replace `WRITE YOUR API HERE` with your own API key:

```python
params = {"key": "YOUR_ACTUAL_API_KEY", "q": city}
```

**Important:** Never upload your actual API key to a public GitHub repository.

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

Documentation: [WeatherAPI Docs](https://www.weatherapi.com/docs/)

## 🚀 Future Improvements

- Add multi-day weather forecasts.
- Improve responsive design for mobile devices.
- Add support for multiple languages.
- Display additional weather metrics.
- Improve error handling and API request management.

## 👨‍💻 Author

**Mohammad Kheybarian**

- GitHub: [@mohammadkheybarian](https://github.com/mohammadkheybarian)
- Repository: [WeatherFlow](https://github.com/mohammadkheybarian/WeatherFlow)

---

<p align="center">
  Made with ❤️ using Python and Flask
</p>
