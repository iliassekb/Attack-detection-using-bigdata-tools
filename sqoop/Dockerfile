# -----------------------------
# Dockerfile pour Spark + Python + numpy + Sqoop (Alpine)
# -----------------------------

# Base Hadoop + Spark
FROM bde2020/spark-master:3.0.0-hadoop3.2

# Passer en root pour installer les packages
USER root

FROM alpine:3.18
# Installer dépendances système
RUN apk add --no-cache python3 py3-pip wget curl bash build-base gfortran

# Mettre à jour pip et installer numpy
RUN pip3 install --upgrade pip setuptools wheel
RUN pip3 install numpy


# Télécharger et installer Sqoop
RUN wget https://archive.apache.org/dist/sqoop/1.4.7/sqoop-1.4.7.bin__hadoop-2.6.0.tar.gz && \
    tar -xzf sqoop-1.4.7.bin__hadoop-2.6.0.tar.gz && \
    mv sqoop-1.4.7.bin__hadoop-2.6.0 /usr/lib/sqoop && \
    rm sqoop-1.4.7.bin__hadoop-2.6.0.tar.gz

# Télécharger le driver JDBC PostgreSQL
RUN wget -O /usr/lib/sqoop/lib/postgresql.jar https://jdbc.postgresql.org/download/postgresql-42.7.3.jar

# Variables d'environnement Sqoop et Hadoop
ENV SQOOP_HOME=/usr/lib/sqoop
ENV PATH=$PATH:$SQOOP_HOME/bin
ENV HADOOP_HOME=/opt/hadoop-3.2.1
ENV HADOOP_CONF_DIR=/etc/hadoop/conf

# Créer le répertoire de configuration Sqoop
RUN mkdir -p /etc/sqoop/conf


# Entrée interactive par défaut
CMD ["bash"]
