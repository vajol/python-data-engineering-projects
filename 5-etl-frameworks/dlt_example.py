import dlt
import requests

# Define the REST API source for weather data
@dlt.resource(write_disposition="append")
def weather_data():
    api_url = "https://api.open-meteo.com/v1/forecast?latitude=35.6895&longitude=139.6917&hourly=temperature_2m"
    response = requests.get(api_url)
    data = response.json()

    # Yield the hourly temperature data
    for timestamp, temperature in zip(data['hourly']['time'], data['hourly']['temperature_2m']):
        record = {
            "timestamp": timestamp,
            "temperature": temperature
        }
        print(f"Processing record: {record}")  # Print the record to the console
        yield record
# Define a DLT pipeline and configure the destination as DuckDB
pipeline = dlt.pipeline(
    pipeline_name="weather_pipeline",
    destination="duckdb",  # Now using DuckDB
    dataset_name="weather_data"  # Dataset name within DuckDB
)

# Run the pipeline, extracting data from the API and loading it into DuckDB
load_info = pipeline.run(weather_data)

# Print the results of the pipeline run
print(load_info)
