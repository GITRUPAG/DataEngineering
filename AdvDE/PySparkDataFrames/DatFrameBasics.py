from pyspark.sql import SparkSession

from pyspark.sql.functions import col

spark = (
    SparkSession.builder
    .appName("MySpark")
    .master("local[*]")
    .getOrCreate()
)

#Parquet

df = spark.read.csv("students.csv", header=True, inferSchema=True) #students/*.csv - all csv files in students folder

["data/d1.csv", "backup/d2.csv"]

df.show()

print(df.dtypes)

df.printSchema()

df1 = spark.read.json("student.json", multiLine = True)

df1.show()

df1.printSchema()