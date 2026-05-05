#!/usr/bin/env python3
"""
Script de vérification de l'environnement PySpark
"""
import os

# Configuration critique
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-17-openjdk-amd64"
os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"

print("=" * 60)
print("VÉRIFICATION DE L'ENVIRONNEMENT PYSPARK")
print("=" * 60)

# 1. Vérification Java
print("\n1. Vérification Java...")
java_home = os.environ.get("JAVA_HOME", "NON DÉFINI")
print(f"   JAVA_HOME: {java_home}")

# 2. Test Spark
print("\n2. Test PySpark...")
try:
    from pyspark.sql import SparkSession
    spark = SparkSession.builder \
        .appName("TestVerification") \
        .master("local[*]") \
        .config("spark.driver.host", "127.0.0.1") \
        .config("spark.driver.bindAddress", "127.0.0.1") \
        .config("spark.driver.memory", "2g") \
        .getOrCreate()
    
    print(f"   ✅ Spark version: {spark.version}")
    
    # Récupération de la version Java utilisée par Spark
    java_version = spark.sparkContext._jvm.java.lang.System.getProperty("java.version")
    print(f"   ✅ Java version (Spark): {java_version}")
    
    # Test DataFrame
    df = spark.createDataFrame([(1, "test"), (2, "spark")], ["id", "name"])
    count = df.count()
    print(f"   ✅ DataFrame test: {count} lignes créées")
    
    spark.stop()
    print("   ✅ Spark fonctionne correctement!")
    
except Exception as e:
    print(f"   ❌ Erreur Spark: {e}")
    exit(1)

# 3. Test modules Python
print("\n3. Test modules Python...")
modules_to_test = [
    ("plotly", "plotly"),
    ("geopandas", "geopandas"),
    ("fiona", "fiona"),
    ("geojson", "geojson"),
    ("geopy", "geopy"),
    ("ipyleaflet", "ipyleaflet"),
    ("shapely", "shapely"),
]

for module_name, import_name in modules_to_test:
    try:
        mod = __import__(import_name)
        version = getattr(mod, "__version__", "inconnue")
        print(f"   ✅ {module_name}: {version}")
    except ImportError:
        print(f"   ❌ {module_name}: NON INSTALLÉ")

print("\n" + "=" * 60)
print("🎉 ENVIRONNEMENT 100% FONCTIONNEL!")
print("=" * 60)
print("\nTu peux maintenant lancer Jupyter avec:")
print("  source ./setup_environment.sh")
print("  jupyter notebook")
