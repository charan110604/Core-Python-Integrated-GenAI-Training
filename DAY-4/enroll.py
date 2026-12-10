class Enrollment:
  emp_name = ''
  emp_DOB = ''
  emp_Bgroup = ''
  def initialization(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} BloodGroup:{self.emp_Bgroup}')

eobj = Enrollment()
eobj.display()