FROM bde2020/hadoop-base:2.0.0-hadoop3.2.1-java8

MAINTAINER Ivan Ermilov <ivan.s.ermilov@gmail.com>

# Install Python3 and pip
RUN apt-get update && \
    apt-get install -y \
        python3 \
        python3-pip \
        python3-dev \
        build-essential \
        curl \
        wget \
        git \
        libpq-dev \
        libssl-dev \
        libffi-dev \
        libblas-dev \
        liblapack-dev \
        libatlas-base-dev \
        gfortran \
        pkg-config \
        libfreetype6-dev \
        libpng-dev \
        libjpeg-dev \
        libhdf5-dev \
        libxml2-dev \
        libxslt-dev \
        zlib1g-dev \
        libbz2-dev \
        liblzma-dev \
        libgomp1 \
        libopenblas-dev \
        liblapacke-dev \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip and install core Python packages
RUN pip3 install --upgrade pip setuptools wheel

# Install comprehensive data science and machine learning libraries
RUN pip3 install --no-cache-dir \
    # Core data science libraries
    numpy==1.24.3 \
    pandas==2.0.3 \
    scipy==1.11.1 \
    matplotlib==3.7.2 \
    seaborn==0.12.2 \
    plotly==5.15.0 \
    bokeh==3.2.2 \
    
    # Machine Learning libraries
    scikit-learn==1.3.0 \
    xgboost==1.7.6 \
    lightgbm==4.0.0 \
    catboost==1.2.0 \
    
    # Deep Learning libraries
    tensorflow==2.13.0 \
    torch==2.0.1 \
    torchvision==0.15.2 \
    keras==2.13.1 \
    
    # Statistical analysis
    statsmodels==0.14.0 \
    pingouin==0.5.3 \
    
    # Data manipulation and visualization
    openpyxl==3.1.2 \
    xlrd==2.0.1 \
    tabula-py==2.7.0 \
    beautifulsoup4==4.12.2 \
    lxml==4.9.3 \
    requests==2.31.0 \
    
    # Database connectors
    psycopg2-binary==2.9.7 \
    pymongo==4.4.1 \
    redis==4.6.0 \
    
    # Big Data and distributed computing
    dask==2023.7.0 \
    vaex==4.15.0 \
    modin==0.20.8 \
    
    # Feature engineering and preprocessing
    feature-engine==1.6.1 \
    category-encoders==2.6.1 \
    imbalanced-learn==0.11.0 \
    
    # Model interpretation and explainability
    shap==0.21.0 \
    lime==0.2.0.1 \
    interpret==0.4.1 \
    
    # Hyperparameter tuning and optimization
    optuna==3.2.0 \
    hyperopt==0.2.7 \
    scikit-optimize==0.9.0 \
    
    # Time series analysis
    prophet==1.1.4 \
    pmdarima==2.0.3 \
    tslearn==0.6.2 \
    
    # Natural Language Processing
    nltk==3.8.1 \
    spacy==3.6.1 \
    textblob==0.17.1 \
    gensim==4.3.1 \
    
    # Computer Vision
    opencv-python==4.8.0.76 \
    pillow==10.0.0 \
    imageio==2.31.1 \
    
    # Geospatial analysis
    geopandas==0.13.2 \
    folium==0.14.0 \
    contextily==1.4.0 \
    
    # Financial analysis
    yfinance==0.2.18 \
    pandas-ta==0.3.14b0 \
    mplfinance==0.12.10b0 \
    
    # Utilities and tools
    tqdm==4.65.0 \
    joblib==1.3.2 \
    python-dotenv==1.0.0 \
    click==8.1.7 \
    rich==13.4.2 \
    typer==0.9.0 \
    
    # Jupyter extensions
    jupyterlab==4.0.3 \
    ipywidgets==8.0.7 \
    jupyter-dash==0.4.2 \
    voila==0.4.0

# Download NLTK data
RUN python3 -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('averaged_perceptron_tagger')"

# Download spaCy English model
RUN python3 -m spacy download en_core_web_sm

# Create additional directories for projects
RUN mkdir -p /opt/hadoop-apps/projects /opt/hadoop-apps/data /opt/hadoop-apps/models

# Set environment variables
ENV PYTHONPATH="${PYTHONPATH}:/opt/hadoop-apps/projects"
ENV PYTHON=python3

HEALTHCHECK CMD curl -f http://localhost:8188/ || exit 1

ENV YARN_CONF_yarn_timeline___service_leveldb___timeline___store_path=/hadoop/yarn/timeline
RUN mkdir -p /hadoop/yarn/timeline
VOLUME /hadoop/yarn/timeline

ADD run.sh /run.sh
RUN chmod a+x /run.sh

EXPOSE 8188

CMD ["/run.sh"]
