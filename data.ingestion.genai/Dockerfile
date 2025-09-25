# Dockerfile for local Glue job testing
FROM amazonlinux:2

# Install python3 and dependencies
RUN yum install -y python3 java-1.8.0-openjdk-devel git && yum clean all
RUN pip3 install --upgrade pip

# Install PySpark to simulate Glue environment
RUN pip3 install pyspark==3.3.2 pyarrow pandas

WORKDIR /app
COPY glue_jobs/curate_payments_job.py /app/

ENTRYPOINT ["python3", "curate_payments_job.py"]
