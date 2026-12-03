
class Matrix:
    def __init__(self, matrix):
        self.matrix = matrix

    def __str__(self):
        return str(self.matrix)

    def zero_matrix(N,M):
        result = [[0 for i in range(M)]for j in range(N)]
        return Matrix(result)

    def matprint(self):
        print(self)

    def cell(self,N,M):
        result = self.matrix[N][M]
        return result

    def summat(matrix1,matrix2):
        S=[row[:] for row in matrix1.matrix]
        for i in range(len(matrix1.matrix[0])):
            for j in range(len(matrix1.matrix)):
                S[j][i] += matrix2.matrix[j][i]
        return Matrix(S)


    def linmult(self,K):
        L = [row[:] for row in self.matrix]
        for i in range(len(self.matrix[0])):
            for j in range(len(self.matrix)):
                L[j][i] = self.matrix[j][i]*K
        return Matrix(L)

    def mult(matrix1,matrix2):
        if len(matrix1.matrix[0])!=len(matrix2.matrix):
            raise ValueError(f"Несовместимые размеры: m x n")

        P = [[0 for j in range(len(matrix2.matrix[0]))] for i in range(len(matrix1.matrix))]
        for i in range(len(matrix1.matrix)):
            for j in range(len(matrix2.matrix[0])):
                for k in range(len(matrix1.matrix[0])):
                    P[i][j] += matrix1.matrix[i][k] * matrix2.matrix[k][j]
        return Matrix(P)

    def det(self):
        n=len(self.matrix)
        m = len(self.matrix[0])
        D=0
        if m!=n:
            raise ValueError(f"Несовместимые размеры: матрица не квадратная")
        if(m==1):
            return self.cell(0,0)
        for j in range (m):
            if (j % 2 == 0):
                I = 1
            else:
                I = -1
            if (self.matrix[0][j] != 0):
                minor = Matrix([row[:j] + row[j + 1:] for row in self.matrix[1:]])
                D += self.matrix[0][j] * I * minor.det()
        return D







A = Matrix([[1, 2], [3, 4]])
B = Matrix([[3, 2], [3, 4]])
C = Matrix.zero_matrix(2,3)# вывод пустой
A.matprint()
B.matprint()
C.matprint()
element = A.cell(1,1)
print (element)
S=Matrix.summat(A,B)
S.matprint()
L=A.linmult(15)
L.matprint()
P=Matrix.mult(A,B)
P.matprint()
print(B.det())
