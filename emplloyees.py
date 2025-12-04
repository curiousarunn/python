class Employee:
  def __init__(self,eid,name,salary):
    self.__eid=eid
    self.__name=name
    self.__salary=salary
        
  def setsal(self,salary):
    if salary>=10000:
      self.__salary=salary
    else:
      self.__salary=None

  def PrintDetails(self):
    print(f"Eid:{self.__eid} Name:{self.__name} salary:{self.__salary}")

ob1=Employee(101,"James",None)
ob1.setsal(30000)
ob1.PrintDetails()
