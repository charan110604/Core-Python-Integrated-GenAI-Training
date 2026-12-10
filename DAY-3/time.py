import time
fobj = open('pin_history.log','a')
pin = 1234
count = 0
max = 3
while(count < max):
  p = input('Enter a pin Number:')
  count = count + 1
  if int(p) == pin:
    fobj.write(f'Success pin is matched - {count} pin entry date/time: {time.ctime()}\n')
    print(f'Success pin is matched - {count}')
    break # exit from loop
  else:
    fobj.write(f'Failed user input pin:{p} - pin entry date/time:{time.ctime()}\n')

if(int(p) != pin):
  print('pin is blocked')
  fobj.write(f'pin is blocked at {time.ctime()}\n')

fobj.close()