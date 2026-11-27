from pyspark.sql import SparkSession
from pyspark.sql.window import Window

from pyspark.sql.functions import *

spark = (
    SparkSession.builder
    .appName("MySpark")
    .master("local[*]")
    .getOrCreate()
)


data = [
    ["rupa", "IT", 5000],
["alice", "IT", 5000],
    ["newAlice", "IT", 6000],
   ["priya", "HR", 3000],
["bob", "HR", 3000],
["rahul", "IT", 1000],
["kiran", "Finance", 1000]
]

columns = ["employee", "department", "salary"]

df = spark.createDataFrame(data, columns)

print("Original Employee data")
df.show()

#Window Specification - providing instructions

window = Window.partitionBy("department").orderBy("salary")

# row_number()

# result = df.withColumn(
#     "row_number",
#     row_number().over(window)
# )
#
# result.show()

#rank()

# result1 = df.withColumn(
#     "rank",
#     rank().over(window)
# )
#
# print("Employee Ranking!!")
# result1.show()

# dense_rank()
# result2 = df.withColumn(
#     "dense_rank",
#     dense_rank().over(window)
# )
#
# result2.show()

# percent_rank
# result_percentRank = df.withColumn(
#     "percent_rank",
#     percent_rank().over(window)
# )
#
# result_percentRank.show()

#ntile()

win = Window.orderBy(df["salary"].desc())

# result_ntile = df.withColumn(
#     "group_number",
#     ntile(4).over(win)
# )
#
# result_ntile.show()

#lag()

# result_lag = df.withColumn(
#     "previous_salary",
#     lag("salary", 1, "NULL").over(win)
# )
#
# result_lag.show()

# lead(column_name, offset, default_value)
#
# df.withColumn(
#     "total_salary",
#     sum("salary").over(window)
# ).withColumn(
# "average_salary",
#     avg("salary").over(window)
# )

# rowsBetween() & rangeBetween()
# define which rows spark should consider when performing calculation

# Win_RowsBetween = Window.orderBy("salary").rowsBetween(-1, 0)
#
# result_rowsBetween = df.withColumn(
#     "total_between",
#     sum("salary").over(Win_RowsBetween)
# )
#
# result_rowsBetween.show()

Win_RangeBetween = Window.orderBy("salary").rangeBetween(-1000, 0)


result_rangeBetween = df.withColumn(
    "total_range between",
    sum("salary").over(Win_RangeBetween)
)

result_rangeBetween.show()







spark.stop()

# rank -1 / totalrows - 1

# first_value()
# last_vale()
# nth_value()


