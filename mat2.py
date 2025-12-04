class Matrix:
    def __init__(self, r, c, mat):
        self.r = r  # number of rows
        self.c = c  # number of columns
        self.mat = []

    def createMat(self):
        for i in range(self.r):
         data = []
         for j in range(self.c):
             num=int(input("enter number"))
             data.append(num)
             self.mat.append(data)

    def add(self,mat):
        for i in range(self.row):
            for j in range(self.col):
                print(self.mat[i][j]+mat[i][j],end=" ")
            print()

    def sub(self,mat):
        for i in range(self.row):
            for j in range(self.row):
                print(self.mat[i][j]-mat[i][j],end=" ")
            print()
        
            
                
    
    def printMat(self):
        for i in range(self.r):
            for j in range(self.c):
                print(self.mat[i][j], end=" ")
            print()

m1=Matrix(3,3)
m1.createMat()
m1.printMat()

m2=Matrix(3,3)
m2.createMat()
m2.printMat()
   