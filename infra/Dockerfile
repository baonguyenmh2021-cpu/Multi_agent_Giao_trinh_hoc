FROM python:3.11-slim
WORKDIR /app
RUN useradd --create-home learner
COPY --chown=learner:learner labs/ ./labs/
USER learner
CMD ["python", "labs/ngay4.py"]
