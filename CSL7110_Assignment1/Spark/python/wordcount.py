from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder.appName("WordCount").getOrCreate()

# Read input file
input_path = "input.txt"
text_file = spark.read.text(input_path)

# Perform WordCount
words = text_file.rdd.flatMap(lambda line: line.value.split(" "))
word_counts = words.map(lambda word: (word, 1)) \
                   .reduceByKey(lambda a, b: a + b)

# Save output
word_counts.saveAsTextFile("output")

spark.stop()
