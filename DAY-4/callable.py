class box:
  def __init__(self):
    self.a = "Hello"
  def __call__(self):
    return self.a

obj = box()
callable(obj)