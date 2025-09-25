# Local testing of Glue job using AWS Glue 4.0 libs container
FROM public.ecr.aws/aws-glue/aws-glue-libs:glue_libs_4.0.0_image_01

WORKDIR /app

# Copy Glue job and optional requirements
COPY curate_payments_job.py /app/glue_jobs/curate_payments_job.py
COPY requirements.txt /app/glue_jobs/requirements.txt

# Install any Python deps into the container (optional for local test)
RUN python3 -m pip install --upgrade pip && \        if [ -f /app/glue_jobs/requirements.txt ]; then pip3 install -r /app/glue_jobs/requirements.txt; fi

# Default command shows Spark version; override with spark-submit for the job.
CMD ["/bin/bash", "-lc", "spark-submit --version"]
