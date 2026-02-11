

FROM python:3.9
# change working directory
WORKDIR /app

# add requirementes file to image
COPY requirements.txt requirements.txt

# install python libraries
RUN pip install \
    --no-cache-dir \
    --default-timeout=300 \
    --retries=10 \
    -r requirements.txt

# append project and date directories to PYTHONPATH \
ENV PYTHONPATH "${PYTHONPATH}:/app"

# add python code \
COPY app/ /app/

ENV PYTHONPATH=/app

#specify default commands
CMD ["python", "main.py"]

