from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("MySpark")
    .master("local[*]")
    .getOrCreate()
)

# numbers = [10, 20, 30, 40, 50]
#
# # a = 10 b = 20
# # res = 10 + 20 = 30
# # a = 30 b = 30
#
# rdd = spark.sparkContext.parallelize(numbers)
#
# # p1 = 10, 20, 30
# #
# # p2 = 40, 50
#
# print(rdd.collect())
#
# print(rdd.count())
#
# print(rdd.first()) # returns the 1st element
#
# print(rdd.take(3))
#
# total = rdd.reduce(lambda a, b: a - b)
#
# print(total)
#
# rdd2 = rdd.filter(lambda x :  x > 20)
#
# rdd2.collect()
#
# rdd3 = rdd.map(lambda  x : x * 2)
#
# rdd3.collect()

sentences = [
    "I love Python",
    "This is Spark"
]

rddSentence = spark.sparkContext.parallelize(sentences)

res = rddSentence.map(lambda sentence: sentence.split())

print(res.collect())

result = rddSentence.flatMap(lambda sentence: sentence.split())

print(result.collect())

sales = [
    ["laptop", 1000],
["Mobile", 5000],
 ["laptop", 2000],
["Mobile", 5000]
]

rdd = spark.sparkContext.parallelize(sales)

product_values = rdd.mapValues(lambda amount : amount * 1.10) # transform the values without changing keys

print(result.collect())

print(rdd.keys().collect())

print(rdd.values().collect())

r = rdd.sortByKey(ascending=False)

r1 = rdd.sortBy(lambda x : x[0])

result = rdd.reduceByKey(lambda a, b : a + b)

print(result.collect())

# groupByKey()

group_rdd = rdd.groupByKey()

for name, sales in group_rdd.collect():
    print(name, list(sales))




sentences = [
    "I love Python",
    "This is Spark",
    "Python is easy"
]
# I 2
# love 1
# Python 2

rdds = spark.sparkContext.parallelize(sentences)

words = rdds.flatMap(lambda sentence : sentence.split())

word_pairs = words.map(lambda word : (word, 1))

#  i - ("i", 1)
# love - ("love", 1)
#
# [
# ("i", 1), "love", 1) , ("python", 1), ("this", 1)
# ]

word_count = word_pairs.reduceByKey(lambda a, b: a+b)

print(word_count.collect())

# rdd.distinct()

# rdd1 =
# rdd2 =
#
# result = rdd1.union(rdd2)

# result = rdd1.intersection(rdd2) # return common elements

r1 = spark.sparkContext.parallelize([10, 20, 30, 60])

r2 = spark.sparkContext.parallelize([10, 30, 50, 20, 10])

# res = r1.subtract(r2) # returns element from 1st RDD that are not presennt in 2nd RDD

r = r2.sortBy(lambda x : x , ascending = False)

counts = r2.countByValue() # returns dict

# {10:1, 30:1}


# AggregateByKey() & CombineByKey()   sortBy()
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

result_res =  rdd.aggregateByKey(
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

























