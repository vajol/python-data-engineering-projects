import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Get the directory of the current script
output_dir = os.path.dirname(os.path.abspath(__file__))

# Generate synthetic network traffic data
np.random.seed(42)
n_samples = 10000
start_date = datetime(2023, 1, 1)

# Generate timestamps
timestamps = [start_date + timedelta(minutes=i*5) for i in range(n_samples)]

# Generate features
packet_count = np.random.poisson(lam=100, size=n_samples)
byte_count = packet_count * np.random.randint(50, 1500, size=n_samples)
source_ip = np.random.randint(0, 256, size=(n_samples, 4))
dest_ip = np.random.randint(0, 256, size=(n_samples, 4))
protocol = np.random.choice(['TCP', 'UDP', 'ICMP'], size=n_samples)

# Generate anomalies (5% of the data)
is_anomaly = np.zeros(n_samples, dtype=bool)
anomaly_indices = np.random.choice(n_samples, size=int(n_samples * 0.05), replace=False)
is_anomaly[anomaly_indices] = True

# Introduce anomalies
packet_count[anomaly_indices] *= np.random.randint(5, 10, size=len(anomaly_indices))
byte_count[anomaly_indices] *= np.random.randint(5, 10, size=len(anomaly_indices))

# Create DataFrame
df = pd.DataFrame({
    'timestamp': timestamps,
    'packet_count': packet_count,
    'byte_count': byte_count,
    'source_ip': ['.'.join(map(str, ip)) for ip in source_ip],
    'dest_ip': ['.'.join(map(str, ip)) for ip in dest_ip],
    'protocol': protocol,
    'is_anomaly': is_anomaly
})

# Save the dataset
data_file = os.path.join(output_dir, 'network_traffic.csv')
df.to_csv(data_file, index=False)

print(f"Network traffic dataset saved to {data_file}")