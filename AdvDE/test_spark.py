from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("MySpark")
    .master("local[*]")
    .getOrCreate()
)

print("pyspark installed successfully")

print(spark.version)

data = [
    (1, "ravi", 85),
(2, "priya", 50),
(3, "rahul", 70),
]

columns = ["id", "name", "marks"]

#create DataFrame
df = spark.createDataFrame(data, columns)
#display dataFrame
df.show()

df.printSchema()

df.select("name", "marks").show()

df.filter(df.marks > 80).show()

df.orderBy("marks").show()

df.orderBy(df.marks.desc()).show()


df.count() # 3 count records


spark.stop()