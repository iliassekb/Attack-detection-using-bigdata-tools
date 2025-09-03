FROM bde2020/spark-master:3.0.0-hadoop3.2

RUN apk add --no-cache python3 py3-pip wget curl bash gcc gfortran openblas-dev lapack-dev shadow \
    && useradd -ms /bin/bash spark \
    && chown -R spark:spark /spark

RUN pip install --upgrade pip

RUN pip install --no-cache-dir numpy

USER spark

