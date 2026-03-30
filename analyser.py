import sqlite3 as yay
import pandas as pd

conn=yay.connect(r"database.sqlite")

tables=pd.read_sql("""SELECT * FROM sqlite_master WHERE type = "table";""",conn)

print(tables)

team=pd.read_sql("""SELECT * FROM Team;""",conn)

print(team)


match=pd.read_sql("""SELECT * FROM Match;""",conn)

print(match)

selectteam=input("What teams matches do you want enter id \n 1 Kolkata Knight Riders\n2  Royal Challengers Bangalore/n 3 Chennai Super Kings\n4 Kings XI Punjab\n5 Rajasthan Royal\n 6 Delhi Daredevils\n7 Mumbai Indians\n 8 Deccan Chargers\n9 Kochi Tuskers Kerala\n10 Pune Warriors\n11 Sunrisers Hyderabad\n12 Rising Pune Supergiants\n13 Gujarat Lions")

selectseason = input("What seasoning do you want 1-9") 

selectseasons = [7,8,9]

wonmatches=pd.read_sql("""SELECT * FROM Match WHERE Match_winner=? AND Season_Id IN (8,9);""",conn,params=(selectteam,))

print(wonmatches)

placeholders = ",".join(["?"] * len(selectseasons))

query="""SELECT AVG(Win_Margin),Match_Winner FROM Match WHERE Season_Id=? GROUP BY Match_Winner ORDER BY AVG(Win_Margin)"""

avgwinmarg=pd.read_sql(query,conn,params=(selectseason,))

query1=f"""SELECT AVG(Win_Margin),Match_Winner FROM Match WHERE Season_Id IN ({placeholders}) GROUP BY Match_Winner ORDER BY AVG(Win_Margin)"""

avgwinmarg1=pd.read_sql(query1,conn,params=selectseasons)

print(avgwinmarg1)