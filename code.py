
from pathlib import Path
import pandas as pd

# Create a simple sample with columns
data = {
    'Name': ['Alice', 'Bob', 'Jack'],
    'Age': [12, 25, 23],
    'City': ['New York', 'Chicago', 'LA']
}

df = pd.DataFrame(data)

# Create directory
data_dir = Path('Data')
data_dir.mkdir(parents=True, exist_ok=True)

# Define the file path
file_path = data_dir / 'sample_data.csv'

# Save DataFrame as CSV
df.to_csv(file_path, index=False)

print(f"CSV file saved to {file_path}")
