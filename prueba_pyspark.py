from pyspark.sql import SparkSession
import os

# Verificamos que Java sea visible
print(f"JAVA_HOME detectado: {os.environ.get('JAVA_HOME')}")

try:
    spark = SparkSession.builder \
        .appName("MiPrimerSparkEnWSL") \
        .master("local[*]") \
        .getOrCreate()

    # Creamos un pequeño DataFrame de prueba
    data = [("Data Engineer", "WSL"), ("Aprendiendo", "PySpark")]
    df = spark.createDataFrame(data, ["Rol", "Entorno"])

    print("\n--- RESULTADO DE SPARK ---")
    df.show()
    print("--------------------------\n")

    spark.stop()
    print("Sesión cerrada con éxito.")

except Exception as e:
    print(f"\n❌ Error al arrancar Spark: {e}")