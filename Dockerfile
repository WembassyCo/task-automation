FROM python:3.11-slim
WORKDIR /app
RUN pip install fastapi uvicorn requests pydantic
COPY app/ ./app/
EXPOSE 8000
ENV OP_URL= OP_API_KEY=
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]