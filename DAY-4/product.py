class product:
  pcost = 100.0
  def f1(self,pc):
    print("B:",self.pcost) # 100.0
    self.pcost = pc # self.pcost =500

obj1 = product()
print("A:",obj1.pcost)   # 100.0
obj1.f1(500) # f1(obj1,500)
print("C:",obj1.pcost)   # 500