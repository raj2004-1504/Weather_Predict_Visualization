import requests
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# -----------------------------
# OpenWeatherMap API Key
# -----------------------------
api_key = "e7189c5c980d41ff76733037e787e952"

# -----------------------------
# City Name
# -----------------------------
city = "Nashik"

# -----------------------------
# API URL
# -----------------------------
url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"

# -----------------------------
# Fetch Data
# -----------------------------
response = requests.get(url)

# Convert response into JSON
data = response.json()

# -----------------------------
# Store Temperature Data
# -----------------------------
times = []
temperatures = []

# Taking first 6 records
for item in data['list'][:6]:
    
    # Time
    dt = item['dt_txt']
    formatted_time = datetime.strptime(dt, "%Y-%m-%d %H:%M:%S")
    
    times.append(formatted_time.strftime("%H:%M"))
    
    # Temperature
    temp = item['main']['temp']
    temperatures.append(temp)

# -----------------------------
# Graph Design
# -----------------------------
sns.set_style("whitegrid")

plt.figure(figsize=(10, 6))

plt.plot(
    times,
    temperatures,
    marker='o',
    linewidth=2
)

# -----------------------------
# Labels and Title
# -----------------------------
plt.title(f"Temperature Trend for {city}", fontsize=16)

plt.xlabel("Time", fontsize=12)
plt.ylabel("Temperature (°C)", fontsize=12)

plt.xticks(rotation=45)

plt.legend(["Temperature"])

plt.tight_layout()

# -----------------------------
# Show Graph
# -----------------------------
plt.show()