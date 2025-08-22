# python 3.13 slim  for issue : CVE-2025-8194

FROM python:3.13-slim

WORKDIR /app


#libpq-dev due to the problem with psycopg2-binary when building the image
RUN apt-get update &&\
    apt-get install -y gcc python3-dev libpq-dev && \  
    rm -rf /var/lib/apt/lists/*

RUN mkdir -p /app/instance && \
    touch /app/instance/app.db && \
    chmod -R a+rwX /app/instance

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

#for CVE-2025-47273
RUN pip install --upgrade pip setuptools wheel 

#for  CVE-2023-5752
RUN python -m pip install --upgrade pip setuptools wheel


ENV FLASK_APP=api-graph.py
ENV FLASK_ENV=production 
ENV SQLALCHEMY_DATABASE_URI=postgresql://Mause:HelloWorld12345@db:5432/db?options=-csearch_path%3Dflask_api

EXPOSE 5000

CMD ["flask", "run", "--host=0.0.0.0"]


#have an issue CVE-2023-24540, CVE-2024-24790, CVE-2025-22871, CVE-2022-30580, CVE-2023-29403, VE-2023-45287 A


#but it is not valid here because i do not use java script


#CVE-2025-7424 issue has no impact because i dont use libxslt


# CVE -2025-8194 not relevant as i dont use tar