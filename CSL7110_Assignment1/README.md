HADOOP MAPREDUCE WORDCOUNT EXECUTION

Name: Rojalin
Roll No: M2DSE1076
Subject: CSL7110 – Machine Learning with Big Data

1. Objective

The objective of this experiment is to install Apache Hadoop in a Linux environment (Ubuntu via WSL) and run the WordCount MapReduce program in standalone (local) mode.

2. Software and Tools Used

Windows 11

Ubuntu (WSL)

OpenJDK (Java)

Apache Hadoop 3.3.6

3. Installation Steps

Ubuntu was first installed using Windows Subsystem for Linux (WSL). Java (OpenJDK) was installed as a prerequisite for Hadoop. After downloading Hadoop 3.3.6, the package was extracted and necessary environment variables were configured in the .bashrc file. The successful installation was verified by executing:

hadoop version

4. Creating the Input File

An input folder was created in the home directory, and a sample text file was generated using the command:

echo "big data analytics big data spark hadoop rojalin das" > input/file.txt

5. Execution of WordCount Program

The WordCount MapReduce example was executed using the Hadoop example JAR file:

hadoop jar $HADOOP_HOME/share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount input output

6. Output Result

The results were displayed using:

cat output/part-r-00000


Sample Output:

analytics 1
big 2
data 2
das 1
hadoop 1
rojalin 1
spark 1

7. Conclusion

The Hadoop framework was successfully installed and configured in standalone mode. The WordCount MapReduce application executed correctly and produced accurate word frequency counts from the input dataset.