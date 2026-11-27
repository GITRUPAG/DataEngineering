from pyspark.sql import SparkSession

from pyspark.sql.functions import col, lit, when, expr, count, sum, avg, min, max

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

# df.withColumn("salary", df.salary.cast("integer"))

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

df.selectExpr("name", "marks * 2 as updated_salary")

df.select(df.marks.alias("updated_marks")).show()

df1 = df.withColumn("country", lit("India"))

df2 = df.withColumn("grade", when(df.marks > 80, "A").when().otherwise("B"))

ff3 = df.withColumn("total_marks", expr("marks * 5"))

df.count() # 3 count records

df.describe().show() # stastical summary


# emp_df =
#
# dept_df =
#
# result = emp_df.join(
#     dept_df,
#     emp_df.dept_id == dept_df.dept_id,
#     "full"
# )
#
# df.select(avg("salary)).alias("total_employees").show()
#
# df.groupby("department").agg(
#     sum("Salary").alias("TOtal"),
#     max("salary")
# ).show()

# window Functions

# name  dept salary  average_salary
# Ravi    IT    30000   360000


spark.stop()



