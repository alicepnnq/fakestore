FROM python:3.10-slim

# Dossier de travail
WORKDIR /app

# Installer dépendances système minimales
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copier requirements et installer dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt

# Installer Streamlit + JupyterLab + ipykernel + pandas + matplotlib + seaborn + plotly
RUN pip install --no-cache-dir streamlit jupyterlab ipykernel pandas matplotlib seaborn plotly
# Copier ton code et les datasets
COPY src/ ./src
COPY data/ ./data
COPY notebooks/ ./notebooks

# Exposer le port Streamlit + Jupyter
EXPOSE 8501 8888

# Lancer le dashboard depuis src/
CMD ["streamlit", "run", "src/dashboard.py", "--server.port=8501", "--server.address=0.0.0.0"]
