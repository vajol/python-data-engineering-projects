from pyflink.datastream import StreamExecutionEnvironment
from pyflink.table import StreamTableEnvironment, DataTypes, TableDescriptor, Schema
from pyflink.table.expressions import col, lit
from pyflink.table.udf import udf
from pyflink.table.window import Tumble
import random
import time

# Set up the execution environment
env = StreamExecutionEnvironment.get_execution_environment()
env.set_parallelism(1)
t_env = StreamTableEnvironment.create(env)

# Define a source function to simulate sensor data
@udf(result_type=DataTypes.ROW([
    DataTypes.FIELD("sensor_id", DataTypes.STRING()),
    DataTypes.FIELD("temperature", DataTypes.FLOAT()),
    DataTypes.FIELD("humidity", DataTypes.FLOAT()),
    DataTypes.FIELD("event_time", DataTypes.TIMESTAMP(3))
]))
def generate_sensor_data():
    sensor_id = f"sensor_{random.randint(1, 10)}"
    temperature = round(random.uniform(20.0, 30.0), 2)
    humidity = round(random.uniform(30.0, 70.0), 2)
    event_time = int(time.time() * 1000)
    return sensor_id, temperature, humidity, event_time

# Create a table from the source function
t_env.create_temporary_table(
    'sensor_data',
    TableDescriptor.for_connector('datagen')
        .schema(Schema.new_builder()
            .column('sensor_id', DataTypes.STRING())
            .column('temperature', DataTypes.FLOAT())
            .column('humidity', DataTypes.FLOAT())
            .column('event_time', DataTypes.TIMESTAMP_LTZ(3))  
            .watermark('event_time', 'event_time - INTERVAL \'5\' SECOND')  # Added watermark definition
            .build())
        .option('rows-per-second', '5')
        .option('fields.sensor_id.kind', 'random')
        .option('fields.temperature.min', '20.0')
        .option('fields.temperature.max', '30.0')
        .option('fields.humidity.min', '30.0')
        .option('fields.humidity.max', '70.0')
        .build()
)

# Define a function to detect temperature anomalies
@udf(result_type=DataTypes.BOOLEAN())
def is_temperature_anomaly(temp, avg_temp):
    return abs(temp - avg_temp) > 5.0

# Process the sensor data
result_table = t_env.from_path('sensor_data') \
    .window(Tumble.over(lit(10).seconds).on(col("event_time")).alias("w")) \
    .group_by(col("sensor_id"), col("w")) \
    .select(
        col("sensor_id").alias("result_sensor_id"),
        col("w").start.alias("window_start"),
        col("w").end.alias("window_end"),
        col("temperature").avg.alias("avg_temperature"),
        col("humidity").avg.alias("avg_humidity")
    )

# Apply the anomaly detection
final_result = result_table \
    .join(t_env.from_path('sensor_data')) \
    .where((col('result_sensor_id') == col('sensor_id')) &
           (col('window_start') <= col('event_time')) &
           (col('window_end') > col('event_time'))) \
    .select(
        col("result_sensor_id"),
        col("window_start"),
        col("window_end"),
        col("avg_temperature"),
        col("avg_humidity"),
        is_temperature_anomaly(
            col("temperature"), 
            col("avg_temperature")
        ).alias("is_anomaly")
    )

# Execute and print results
t_env.execute_sql("""
    CREATE TABLE print_sink (
        sensor_id STRING,
        window_start TIMESTAMP(3),
        window_end TIMESTAMP(3),
        avg_temperature FLOAT,
        avg_humidity FLOAT,
        is_anomaly BOOLEAN
    ) WITH (
        'connector' = 'print'
    )
""")

final_result.execute_insert('print_sink').wait()

# Execute the Flink job
env.execute("IoT Sensor Data Processing")