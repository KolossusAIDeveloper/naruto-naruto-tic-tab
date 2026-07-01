FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY tic_tac_toe.py .

EXPOSE 8501

CMD ["streamlit", "run", "tic_tac_toe.py", "--server.port=8501", "--server.address=0.0.0.0"]
