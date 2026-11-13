from pyspark.sql import SparkSession

from pyspark.sql.functions import col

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
    (1, "rahul", 85)
]

columns = ["id", "name", "marks"]

#create DataFrame
df = spark.createDataFrame(data, columns)

#display dataFrame
# df.show()
#
# df.printSchema()
#
# print(df.columns)
#
# print(df.dtypes)
#
# df.select("name", "marks").show()
#
df_filtered = df.filter(df.marks > 80)

df_filtered.show()
#
# df.filter( (df.marks > 80) & (df.marks < 85) ).show()

print("ADD Column ")

df2 = df.withColumn("total_marks", col("marks")*2) # create and update
df2.show()

df3 = df.withColumnRenamed("name", "stu_name") # rename column

df3.show()

df4 = df.drop("total_marks")  # remove Column

df4.show()

# REmove duplicates

df.distinct().show()

df.select("id").distinct().show() # get id unique values

df.orderBy("marks").show()

df.orderBy(df.marks.desc()).show()

# df.orderBy(col("marks").desc(), col("dept").desc()).show()

df.limit(3).show()





df.count() # 3 count records

df.describe().show()

spark.stop()


spark.read_csv("")
df.filter()
df.groupby("city")


df.show()
