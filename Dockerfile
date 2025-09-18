FROM python:3.12-slim
WORKDIR /romaniuk
COPY lab2.py .
RUN pip install googletrans==3.1.0a0
CMD ["python", "lab2.py"]