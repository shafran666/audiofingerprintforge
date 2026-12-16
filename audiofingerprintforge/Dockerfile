FROM python:3.12-slim-bookworm
ENV OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg libchromaprint-tools && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir --only-binary=:all: numpy==2.5.5 scipy==1.18.1
COPY engine.py aff.py /opt/aff/
COPY run.sh /usr/local/bin/aff
RUN chmod 755 /usr/local/bin/aff
CMD ["sleep", "infinity"]
