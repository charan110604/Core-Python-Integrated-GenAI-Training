class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')
    super().display()

Cobj = customer()
Cobj.display()

class Pa:
  pass
class Pb(Pa):
  pass
class Pc(Pb):
  pass

print(Pc.__mro__)
