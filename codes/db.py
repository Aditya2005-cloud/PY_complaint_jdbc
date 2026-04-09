import oracledb
def get_connection():
 return oracledb.connect(
 user="system",
 password="Oracle12345",
 dsn="localhost:1521/XE"
 )
