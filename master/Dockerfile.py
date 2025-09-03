# -----------------------------
# Dockerfile pour Spark Master + numpy
# -----------------------------

# Base Hadoop + Spark
FROM bde2020/spark-base:3.0.0-hadoop3.2

# Mainteneurs
LABEL maintainer="Gezim Sejdiu <g.sejdiu@gmail.com>, Giannis Mouchakis <gmouchakis@gmail.com>"

# Passer en root pour installer les packages
USER root

# Installer Python3, pip et bash (Alpine)
RUN apk add --no-cache python3 py3-pip bash

# Installer numpy
RUN pip3 install --no-cache-dir numpy

# Revenir à l'utilisateur spark pour l'exécution
USER spark

# Copier le script master
COPY master.sh /

# Variables d'environnement
ENV SPARK_MASTER_PORT=7077
ENV SPARK_MASTER_WEBUI_PORT=8080
ENV SPARK_MASTER_LOG=/spark/logs

# Exposer les ports
EXPOSE 8080 7077 6066

# Commande par défaut
CMD ["/bin/bash", "/master.sh"]
