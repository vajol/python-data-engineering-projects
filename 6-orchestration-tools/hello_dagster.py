from dagster import op, job, Definitions

@op
def hello():
    return "Hello, Dagster!"

@op
def print_message(message):
    print(message)

@job
def hello_job():
    print_message(hello())

defs = Definitions(
    jobs=[hello_job]
)