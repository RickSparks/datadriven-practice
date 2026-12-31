from pyspark.sql import functions as F


users = spark.read.table("users")
user_sessions = spark.read.table("user_sessions")

#result = spark.sql(
#        """
#          SELECT username, count(*) as session_count
#          FROM users u
#          join user_sessions us on u.user_id = us.user_id
#          group by username
#          having session_count >= 3 
#          order by session_count desc, username
#        """
#)


result = users.select("user_id", "username")
          .join(user_sessions.select("session_id", "user_id"), on = 'user_id')
          .select("username","session_id")
          .groupBy("username")
          .agg(F.count("session_id").alias("session_count"))
          .filter("session_count >= 3")
          .orderBy(F.col("session_count").desc(), F.col("username").asc())
