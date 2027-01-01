FROM python:3.12-slim
WORKDIR /app
COPY requirements-app.txt .
RUN pip install --no-cache-dir -r requirements-app.txt && useradd -m agentlab && mkdir -p /data && chown agentlab:agentlab /data
COPY integrations/job_api.py integrations/worker.py integrations/redis_cache.py ./
USER agentlab
ENV JOB_DB=/data/jobs.db
CMD ["uvicorn","job_api:from_env","--factory","--host","0.0.0.0","--port","8000"]
