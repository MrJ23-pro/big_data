#!/bin/bash
# =============================================================================
# Setup script pour l'environnement Big Data PySpark
# Date: 2025-05-05
# =============================================================================

echo "=== Configuration de l'environnement PySpark ==="

# -----------------------------------------------------------------------------
# 1. Configuration de JAVA_HOME pour Java 17 (requis par Spark 4.1.1)
# -----------------------------------------------------------------------------
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
export PATH=$JAVA_HOME/bin:$PATH

# Vérification
echo ""
echo "Java version:"
java -version 2>&1 | head -3

echo ""
echo "JAVA_HOME: $JAVA_HOME"

# -----------------------------------------------------------------------------
# 2. Configuration Spark pour éviter les problèmes réseau
# -----------------------------------------------------------------------------
export SPARK_LOCAL_IP=127.0.0.1
export SPARK_HOME=$(python3 -c "import pyspark; print(pyspark.__path__[0])" 2>/dev/null || echo "")

echo ""
echo "SPARK_LOCAL_IP: $SPARK_LOCAL_IP"
echo "SPARK_HOME: $SPARK_HOME"

# -----------------------------------------------------------------------------
# 3. Configuration pour Jupyter (si besoin)
# -----------------------------------------------------------------------------
export PYSPARK_PYTHON=python3
export PYSPARK_DRIVER_PYTHON=python3

echo ""
echo "PYSPARK_PYTHON: $PYSPARK_PYTHON"
echo "PYSPARK_DRIVER_PYTHON: $PYSPARK_DRIVER_PYTHON"

echo ""
echo "=== Environnement configuré avec succès ==="
echo "Tu peux maintenant lancer: jupyter notebook"
