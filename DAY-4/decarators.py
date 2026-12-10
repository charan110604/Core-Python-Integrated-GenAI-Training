def f1(arg):
  def f2(*args,**kwargs):
    arg()
  return f2

def app1():
  print("<h1>App1 features</h1>")

app1 = f1(app1)
app1()