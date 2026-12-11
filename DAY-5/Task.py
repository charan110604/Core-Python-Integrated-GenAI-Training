import sqlite3
conn = sqlite3.connect('emp.db')
if not (conn):
  print('DB connection is failed')
  exit()
sth = conn.cursor()
sth.execute("create table emp(eid INT,ename TEXT,edept TEXT,eplace TEXT,ecost INT)")

with open('emp.csv') as fobj:
  for var in fobj:
    eid,ename,edept,eplace,ecost = var.split(',')
    sth.execute('insert into emp(eid,ename,edept,eplace,ecost) values(?,?,?,?,?)',(eid,ename,edept,eplace,ecost))
dept = input('Enter a search dept:')
sth.execute("select *from emp where edept = ?",(dept,))
for var in sth:
  print(var)
  eID,eNAME,eDEPT,ePLACE,eCost = var
  with open('r1.log','a') as wobj:
    wobj.write(f'{eNAME}:{eDEPT}:{ePLACE}\n')

conn.close()