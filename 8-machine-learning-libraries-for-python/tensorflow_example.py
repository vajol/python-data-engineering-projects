import os
import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt

# Get the directory of the current script
output_dir = os.path.dirname(os.path.abspath(__file__))

# Load and preprocess the data
def load_data(filename):
    data_path = os.path.join(output_dir, filename)
    df = pd.read_csv(data_path)
    df['Date'] = pd.to_datetime(df['Date'])
    df.set_index('Date', inplace=True)
    return df

# Create windowed dataset
def create_dataset(data, time_steps=1):
    X, y = [], []
    for i in range(len(data) - time_steps):
        X.append(data[i:(i + time_steps), 0])
        y.append(data[i + time_steps, 0])
    return np.array(X), np.array(y)

# Load the data
df = load_data('energy_consumption.csv')
data = df['Consumption'].values.reshape(-1, 1)

# Normalize the data
scaler = MinMaxScaler(feature_range=(0, 1))
data_scaled = scaler.fit_transform(data)

# Prepare the data for LSTM
time_steps = 60  # Use 60 past time steps to predict the next one
X, y = create_dataset(data_scaled, time_steps)

# Reshape input for LSTM [samples, time steps, features]
X = np.reshape(X, (X.shape[0], X.shape[1], 1))

# Split the data into train and test sets
train_size = int(len(X) * 0.8)
X_train, X_test = X[:train_size], X[train_size:]
y_train, y_test = y[:train_size], y[train_size:]

# Build the LSTM model
model = Sequential([
    LSTM(50, activation='relu', input_shape=(time_steps, 1), return_sequences=True),
    LSTM(50, activation='relu'),
    Dense(1)
])

model.compile(optimizer='adam', loss='mse')

# Train the model
history = model.fit(X_train, y_train, epochs=50, batch_size=32, validation_split=0.2, verbose=1)

# Evaluate the model
loss = model.evaluate(X_test, y_test)
print(f'Test Loss: {loss}')

# Make predictions
train_predict = model.predict(X_train)
test_predict = model.predict(X_test)

# Invert predictions to original scale
train_predict = scaler.inverse_transform(train_predict)
y_train = scaler.inverse_transform([y_train])
test_predict = scaler.inverse_transform(test_predict)
y_test = scaler.inverse_transform(y_test.reshape(-1, 1))

# Forecast future values
last_60_days = data_scaled[-60:]
future_days = 30
future_pred = []

for _ in range(future_days):
    next_pred = model.predict(last_60_days.reshape(1, 60, 1))
    future_pred.append(next_pred[0, 0])
    last_60_days = np.roll(last_60_days, -1)
    last_60_days[-1] = next_pred

future_pred = scaler.inverse_transform(np.array(future_pred).reshape(-1, 1))

# Save the model
model_path = os.path.join(output_dir, 'energy_forecast_model.keras')
model.save(model_path)

# Load the model (simulating deployment)
loaded_model = tf.keras.models.load_model(model_path)

# Prepare data for plotting
test_size = len(y_test)
plot_index = df.index[-test_size:]

# Visualize the results
plt.figure(figsize=(15, 6))
plt.plot(plot_index, y_test, label='Actual')
plt.plot(plot_index, test_predict, label='Predicted')

# Forecast future values
last_date = df.index[-1]
future_dates = pd.date_range(start=last_date + pd.Timedelta(days=1), periods=future_days)
plt.plot(future_dates, future_pred, label='Forecast')

plt.title('Energy Consumption Forecast')
plt.xlabel('Date')
plt.ylabel('Energy Consumption')
plt.legend()
plt.savefig(os.path.join(output_dir, 'energy_forecast.png'))
plt.close()

print("Forecasting and visualization completed. Check the output directory for results.")