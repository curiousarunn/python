class Matrix:
    """
    Implements a matrix with add, sub, and mul operations.
    """
    def __init__(self, r, c, data):
        self.r = r  # number of rows
        self.c = c  # number of columns
        self.data = data

    def add(self, other):
        """Matrix addition (A + B). Requires A.r == B.r and A.c == B.c."""
        if self.r != other.r or self.c != other.c:
            return None
        
        result_data = [
            [self.data[i][j] + other.data[i][j] for j in range(self.c)]
            for i in range(self.r)
        ]
        return Matrix(self.r, self.c, result_data)

    def sub(self, other):
        """Matrix subtraction (A - B). Requires A.r == B.r and A.c == B.c."""
        if self.r != other.r or self.c != other.c:
            return None
        
        result_data = [
            [self.data[i][j] - other.data[i][j] for j in range(self.c)]
            for i in range(self.r)
        ]
        return Matrix(self.r, self.c, result_data)

    def mul(self, other):
        """Matrix multiplication (A * B). Requires A.c == B.r."""
        if self.c != other.r:
            return None
        
        result_r = self.r
        result_c = other.c
        
        result_data = [
            [
                sum(self.data[i][k] * other.data[k][j] for k in range(self.c))
                for j in range(result_c)
            ]
            for i in range(result_r)
        ]
        return Matrix(result_r, result_c, result_data)

    def print_matrix(self):
        """Prints the matrix elements row by row."""
        for row in self.data:
            print(*(str(x) for x in row))

def read_matrix():
    """Reads matrix dimensions and data from input."""
    try:
        r, c = map(int, input().split())
        data = [list(map(int, input().split())) for _ in range(r)]
        return Matrix(r, c, data)
    except:
        return None # Return None if input fails

def main():
    # Read matrices A and B
    matrix_a = read_matrix()
    matrix_b = read_matrix()
    
    # Read operation type
    try:
        operation = input().strip().upper()
    except:
        print("ERROR")
        return

    result_matrix = None
    
    if operation == "ADD":
        result_matrix = matrix_a.add(matrix_b)
    elif operation == "SUB":
        result_matrix = matrix_a.sub(matrix_b)
    elif operation == "MUL":
        result_matrix = matrix_a.mul(matrix_b)
    else:
        # Handle unknown operation
        print("ERROR")
        return

    # Output result or error
    if result_matrix is None:
        print("ERROR")
    else:
        result_matrix.print_matrix()

if __name__ == "__main__":
    main()