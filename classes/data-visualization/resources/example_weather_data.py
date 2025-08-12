import csv
import random
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Define the number of days for the forecast
# num_days = 365

# # Define the weather parameters
# weather_conditions = ['Sunny', 'Cloudy', 'Rainy', 'Stormy', 'Snowy']

# # Generate smooth temperature data using a sine wave
# days = np.arange(num_days)
# temperatures = 15 + 10 * np.sin(2 * np.pi * days / 365) + 5 * np.random.randn(num_days)

# # Generate smooth humidity data using a sine wave
# humidities = 50 + 20 * np.sin(2 * np.pi * days / 365 + np.pi / 4) + 10 * np.random.randn(num_days)

# # Generate smooth wind speed data using a sine wave
# wind_speeds = 5 + 5 * np.sin(2 * np.pi * days / 365 + np.pi / 2) + 2 * np.random.randn(num_days)

# # Create a list of dates
# start_date = datetime.now()
# dates = [start_date + timedelta(days=i) for i in range(num_days)]

# # Create the CSV file
# with open('weather_forecast.csv', mode='w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['Date', 'Condition', 'Temperature (C)', 'Humidity (%)', 'Wind Speed (km/h)'])

#     for i in range(num_days):
#         writer.writerow([
#             dates[i].strftime('%Y-%m-%d'),
#             random.choice(weather_conditions),
#             round(temperatures[i], 2),
#             round(humidities[i], 2),
#             round(wind_speeds[i], 2)
#         ])

# print("CSV file 'weather_forecast.csv' created successfully.")

# Read the weather data
df_weather = pd.read_csv('weather_forecast.csv')

# Convert the 'Date' column to datetime objects
df_weather['Date'] = pd.to_datetime(df_weather['Date'])

# Print the first few rows of the dataframe
print(df_weather.head())


# Make a plot of the weather data
plt.figure(figsize=(10, 6))
# plt.plot(np.array(df_weather['Date']), np.array(df_weather['Temperature (C)']), label='Temperature (C)')
# plt.plot(np.array(df_weather['Date']), np.array(df_weather['Humidity (%)']), label='Humidity (%)')
# plt.plot(np.array(df_weather['Date']), np.array(df_weather['Wind Speed (km/h)']), label='Wind Speed (km/h)')

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.scatter(np.array(df_weather['Temperature (C)'][0:194]), np.array(df_weather['Humidity (%)'][0:194]))
plt.xlabel('Temperature')
plt.ylabel('Humidity')
plt.title('Temp vs Humidity')

plt.subplot(1, 2, 2)
plt.scatter(np.array(df_weather['Temperature (C)'][0:194]), np.array(df_weather['Wind Speed (km/h)'][0:194]))
plt.xlabel('Temperature')
plt.ylabel('Wind Speed')
plt.title('Temp vs Wind Speed')
plt.show()

# Add a horizontal line at 20 degrees temperature
# plt.axhline(y=20, color='red', linestyle='--', label='20°C')

# plt.xlabel('Date')
# plt.ylabel('Value')
# plt.title('Weather Forecast')
# plt.legend()
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()

from scipy.stats import pearsonr
temp_hum_corr, _ = pearsonr(df_weather['Temperature (C)'], df_weather['Humidity (%)'])
temp_wind_corr, _ = pearsonr(df_weather['Temperature (C)'], df_weather['Wind Speed (km/h)'])

print(f"Pearson Correlation (Temp-Humidity): {temp_hum_corr}")
print(f"Pearson Correlation (Temp-Wind Speed): {temp_wind_corr}")