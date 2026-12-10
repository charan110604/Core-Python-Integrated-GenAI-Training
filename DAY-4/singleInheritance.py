class product:
  pname = 'pX'
  pid = 'P123' # product ID

class customer(product): # single inheritance
  cname = 'cusA'
  pid = 45 # pin number
  var = product.pid # we can access parent class attribute

Cobj = customer()
print(Cobj.pname,Cobj.cname)
print(Cobj.pid)
print(Cobj.var)