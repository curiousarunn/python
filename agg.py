class Address:
    def __init__(self,bno,street,city,state,pin):
        self.bno=bno
        self.street=street
        self.city=city
        self.state=state
        self.pin=pin
    def __str__(self):
        return f"""Address:
        Bno:{self.bno}
        Street:{self.street}
        City:{self.city}
        State:{self.state}
        Pin:{self.pin}"""

class student:
    def __init__(self,rollno,name,marks,address):
        self.rollno=rollno
        self.name=name
        self.marks=marks
        self.address=address
    def __str__(self):
        return f'''
        Roll No:{self.rollno}
        Name:{self.name}
        Marks:{self.marks}
        Address:{self.address}'''

     
    
    class faculty:
        def __init__(self,empid,name,dept,address):
            self.empid=empid
            self.name=name
            self.dept=dept
            self.address=address
        def __str__(self):
            return f'''
            Emp Id:{self.empid}
            Name:{self.name}
            Dept:{self.dept}
            Address:{self.address}'''