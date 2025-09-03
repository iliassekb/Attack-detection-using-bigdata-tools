# Python Data Science and Machine Learning Environment Setup

This document describes the comprehensive Python data science and machine learning environment that has been integrated into your Docker Hadoop Spark environment.

## Overview

All Docker containers in your environment now include Python 3 with a comprehensive set of data science and machine learning libraries. This allows you to:

- Run Python scripts directly in any container
- Use PySpark for distributed data processing
- Perform machine learning and deep learning tasks
- Access data science tools from any service in the stack

## What's Included

### Core Data Science Libraries
- **NumPy** (1.24.3) - Numerical computing
- **Pandas** (2.0.3) - Data manipulation and analysis
- **SciPy** (1.11.1) - Scientific computing
- **Matplotlib** (3.7.2) - Plotting and visualization
- **Seaborn** (0.12.2) - Statistical data visualization
- **Plotly** (5.15.0) - Interactive plotting
- **Bokeh** (3.2.2) - Interactive web plotting

### Machine Learning Libraries
- **Scikit-learn** (1.3.0) - Machine learning algorithms
- **XGBoost** (1.7.6) - Gradient boosting
- **LightGBM** (4.0.0) - Light gradient boosting
- **CatBoost** (1.2.0) - Categorical boosting

### Deep Learning Libraries
- **TensorFlow** (2.13.0) - Deep learning framework
- **PyTorch** (2.0.1) - Deep learning framework
- **Keras** (2.13.1) - High-level neural networks API

### Statistical Analysis
- **Statsmodels** (0.14.0) - Statistical models
- **Pingouin** (0.5.3) - Statistical testing

### Data Manipulation and Visualization
- **OpenPyXL** (3.1.2) - Excel file handling
- **BeautifulSoup4** (4.12.2) - Web scraping
- **Requests** (2.31.0) - HTTP library

### Database Connectors
- **Psycopg2** (2.9.7) - PostgreSQL adapter
- **PyMongo** (4.4.1) - MongoDB driver
- **Redis** (4.6.0) - Redis client

### Big Data and Distributed Computing
- **Dask** (2023.7.0) - Parallel computing
- **Vaex** (4.15.0) - Big data processing
- **Modin** (0.20.8) - Pandas acceleration

### Feature Engineering and Preprocessing
- **Feature-engine** (1.6.1) - Feature engineering
- **Category-encoders** (2.6.1) - Categorical encoding
- **Imbalanced-learn** (0.11.0) - Imbalanced datasets

### Model Interpretation and Explainability
- **SHAP** (0.21.0) - Model explanations
- **LIME** (0.2.0.1) - Local interpretable explanations
- **Interpret** (0.4.1) - Model interpretability

### Hyperparameter Tuning and Optimization
- **Optuna** (3.2.0) - Hyperparameter optimization
- **Hyperopt** (0.2.7) - Distributed hyperparameter optimization
- **Scikit-optimize** (0.9.0) - Sequential model-based optimization

### Time Series Analysis
- **Prophet** (1.1.4) - Forecasting
- **Pmdarima** (2.0.3) - Auto ARIMA
- **Tslearn** (0.6.2) - Time series learning

### Natural Language Processing
- **NLTK** (3.8.1) - Natural language toolkit
- **spaCy** (3.6.1) - Industrial-strength NLP
- **TextBlob** (0.17.1) - Text processing
- **Gensim** (4.3.1) - Topic modeling

### Computer Vision
- **OpenCV** (4.8.0.76) - Computer vision
- **Pillow** (10.0.0) - Image processing
- **ImageIO** (2.31.1) - Image I/O

### Geospatial Analysis
- **GeoPandas** (0.13.2) - Geospatial data
- **Folium** (0.14.0) - Interactive maps
- **Contextily** (1.4.0) - Context maps

### Financial Analysis
- **YFinance** (0.2.18) - Yahoo Finance data
- **Pandas-TA** (0.3.14b0) - Technical analysis
- **Mplfinance** (0.12.10b0) - Financial plotting

### Utilities and Tools
- **TQDM** (4.65.0) - Progress bars
- **Joblib** (1.3.2) - Parallel processing
- **Rich** (13.4.2) - Rich text and formatting
- **Typer** (0.9.0) - CLI building

### Jupyter Extensions
- **JupyterLab** (4.0.3) - Next-generation notebook interface
- **IPyWidgets** (8.0.7) - Interactive widgets
- **Jupyter-Dash** (0.4.2) - Dash integration
- **Voila** (0.4.0) - Dashboard deployment

## Environment Variables

The following environment variables are set in all containers:

```bash
PYTHONPATH="${PYTHONPATH}:/opt/spark-apps/projects"  # For Spark containers
PYTHONPATH="${PYTHONPATH}:/opt/hadoop-apps/projects" # For Hadoop containers
PYSPARK_PYTHON=python3                               # PySpark Python interpreter
PYSPARK_DRIVER_PYTHON=python3                        # PySpark driver Python interpreter
PYTHON=python3                                       # Default Python interpreter
```

## Directory Structure

Each container creates the following directory structure:

```
/opt/spark-apps/          # Spark containers
├── projects/             # Your Python projects
├── data/                 # Data files
└── models/               # Trained models

/opt/hadoop-apps/         # Hadoop containers
├── projects/             # Your Python projects
├── data/                 # Data files
└── models/               # Trained models
```

## Usage Examples

### Running Python Scripts in Containers

You can execute Python scripts directly in any container:

```bash
# In a Spark container
docker exec -it spark-master python3 /opt/spark-apps/projects/your_script.py

# In a Hadoop container
docker exec -it namenode python3 /opt/hadoop-apps/projects/your_script.py
```

### Using PySpark

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("DataScienceJob") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

# Your PySpark code here
```

### Machine Learning with Scikit-learn

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load data
data = pd.read_csv('/opt/spark-apps/data/your_data.csv')

# Train model
X = data.drop('target', axis=1)
y = data['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"Accuracy: {accuracy}")
```

## Pre-downloaded Data

The following data is automatically downloaded during container build:

- **NLTK Data**: punkt, stopwords, wordnet, averaged_perceptron_tagger
- **spaCy Model**: en_core_web_sm (English language model)

## Building and Running

To rebuild your containers with the new Python environment:

```bash
# Rebuild all containers
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# Or rebuild specific services
docker-compose build --no-cache spark-master spark-worker-1 namenode datanode
```

## Performance Considerations

- The first startup will take longer due to Python package installation
- Consider using multi-stage builds for production to reduce image size
- Some packages like TensorFlow and PyTorch are large; ensure sufficient disk space
- For production, consider creating a base image with all Python packages pre-installed

## Troubleshooting

### Common Issues

1. **Memory Issues**: Some ML libraries require significant memory. Ensure containers have adequate memory allocation.

2. **Package Conflicts**: If you encounter package conflicts, you can modify the Dockerfiles to use compatible versions.

3. **Build Failures**: If builds fail due to network issues, retry the build command.

### Verification

To verify the Python environment is working:

```bash
# Check Python version
docker exec -it spark-master python3 --version

# List installed packages
docker exec -it spark-master pip3 list

# Test import
docker exec -it spark-master python3 -c "import numpy, pandas, sklearn; print('All packages imported successfully!')"
```

## Next Steps

1. **Customize**: Modify the Dockerfiles to add/remove packages based on your needs
2. **Optimize**: Consider creating a base image with all packages for faster builds
3. **Extend**: Add your own Python scripts and projects to the projects directories
4. **Monitor**: Use the integrated Jupyter notebooks for interactive development

## Support

For issues or questions about the Python environment setup, check:
- Docker logs: `docker-compose logs [service-name]`
- Container status: `docker-compose ps`
- Package installation: `docker exec -it [container] pip3 list`
