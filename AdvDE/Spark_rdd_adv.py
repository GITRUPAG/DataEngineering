from pyspark.sql import SparkSession

from pyspark import StorageLevel

spark = (
    SparkSession.builder
    .appName("MySpark")
    .master("local[*]")
    .getOrCreate()
)

# AggregateByKey() & CombineByKey()

employees = [
    ("IT", 3000),
("HR", 1000),
("IT", 4000),
("HR", 5000),
("Finance", 7000),
("IT", 5000)
]
# salary = 3000
#
# total = 0 + 3000 = 3000
# count = 0 +1 = 1
#
# salary= 4000
# total = 3000 + 400 = 7000
# count = 2
#
# salary = 5000
#
# total = 12000
# count = 3
#
# avg = total / 3 = 4000
# IT - 0
# 0 + 3000 = Total = 3000


# rdd.aggregateByKey(zeroValue=, seqFunc, combFun  )

rdd_emp = spark.sparkContext.parallelize(employees)

result_res =rdd_emp.aggregateByKey(
    (0, 0),

    lambda acc, salary:(
        acc[0] + salary,
        acc[1] + 1
    ),
    lambda a, b:(
        a[0] + b[0],
        a[1] + b[1]
    )
)

print(result_res.collect())

average = result_res.mapValues(
    lambda x : x[0] / x[1]
)

print(average.collect())


employees = [
    ("IT", 3000),
("HR", 1000),
("IT", 4000),
("HR", 5000),
("Finance", 7000),
("IT", 5000)
]

# (3000, 1)
#
# total = 3000 + 4000 = 7000
# count = 2
#
# (7000, 2)
#
# (12000, 3)

rc = rdd_emp.combineByKey(
    lambda  salary : (salary, 1),

    # add another salary
    lambda acc, salary :(
        acc[0] + salary,
        acc[1] + 1
    ),
    lambda a, b:(
        a[0] + b[0],
        a[1] + b[1]
    )
)

print(rc.collect())

# Partitioning

employees = [
    ("IT", 3000),
("HR", 1000),
("IT", 4000),
("HR", 5000),
("Finance", 7000),
("IT", 5000)
]

rdd_partition = rdd_emp.partitionBy(5)

print(rdd_partition.getNumPartitions())

print(rdd_partition.glom().collect())

# coalesce()

filter_rdd = rdd_emp.filter(lambda x : x > 5000)

small_rdd = filter_rdd.coalesce(2)

rdd_emp.repartition(5)

# caching

numbers = spark.sparkContext.parallelize([10, 20, 30, 40, 50])

res_num = numbers.filter(lambda x : x > 20)

res_num.cache()
res_num.persist(StorageLevel.MEMORY_ONLY())

print(res_num.collect())
print(res_num.count())

res_num.unpersist() # remove cached data

# read the question -> apply a formula -> calculate values -> filtering -> solve

# lineage -> history of transformations used to create on RDD

rdd1 = spark.sparkContext.parallelize([10, 20, 30, 40, 50])

spark.sparkContext.setCheckPointDir("/")

rdd2 = rdd1.filter(lambda x : x > 20)

rdd2.checkpoint()

print(rdd2.collect())

print(rdd2.isCheckpointed())

rdd3 = rdd2.map(lambda x : x * 2)

rdd4 = rdd3.filter(lambda x : x > 600)

# mapPartition() -> processes all records in one partition together

rdd3 = rdd2.mapPartition(lambda x : x *2)

spark.stop()












