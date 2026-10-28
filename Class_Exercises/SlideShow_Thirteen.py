#SlideShow Thirteen

# Create a list of the values -------------------------------------
# use arithmetic to index the values
matrix = [ 1, 9, -13, 20, 5, -6 ]
nrows = 2
ncols = 3
print("Matrix as list:",matrix)

# Access to matrix element (i+1,j+1): matrix[i*ncols+j]
print("Element at (1,2):",matrix[0*ncols+1])
print("Element at (2,1):",matrix[1*ncols+0])

# All elements, row-wise.
for i in range(nrows):
    for j in range(ncols):
        print(matrix[i*ncols+j], end=" ")
    print()
print()

# All elements, column-wise.
for j in range(ncols):
    for i in range(nrows):
        print(matrix[i*ncols+j], end=" ")
    print()
print()

# Create a list of lists, each item is a row------------------------
matrix = [[ 1, 9, -13 ], [ 20, 5, -6 ]]
nrows = len(matrix)
ncols = len(matrix[0])
print("Matrix as list of lists:",matrix)

# Access to matrix element (i+1,j+1): matrix[i][j]
print("Element at (1,2):",matrix[0][1])
print("Element at (2,1):",matrix[1][0])

# All elements, row-wise.
for i in range(nrows):
    for j in range(ncols):
        print(matrix[i][j], end=" ")
    print()
print()

# Create a dictionary with tuple keys------------------------------
values = [ 1, 9, -13, 20, 5, -6]
matrix = {}; nrows = 2; ncols = 3
for i in range(nrows):
    for j in range(ncols):
        matrix[(i,j)] = values.pop(0)
print("Matrix as dictionary:",matrix)

# Access to element (i+1,j+1): matrix[(i,j)] or matrix[i,j]
print("Element at (1,2):",matrix[(0,1)])
print("Element at (2,1):",matrix[1,0])

# All elements, row-wise.
for i in range(nrows):
    for j in range(ncols):
        print(matrix[i,j], end=" ")
    print()
print()

import numpy as np#-------------------------------------------------

# initialize with list of lists: use np.array
matrix = np.array([[ 1, 9, -13 ], [ 20, 5, -6 ]])
print(matrix)
# Use matrix.shape to get # of rows and columns
nrows,ncols = matrix.shape

# Access to matrix element (i+1,j+1): matrix[i,j]
print("Element at (1,2):",matrix[0,1])
print("Element at (2,1):",matrix[1,0])

# All elements, row-wise.
for i in range(nrows):
    for j in range(ncols):
        print(matrix[i,j], end=" ")
    print()
print()

import numpy as np#-------------------------------------------------
# initialize with list of lists
matrix = np.array([[ 1, 9, -13 ], [ 20, 5, -6 ]])
print(matrix)

# Access to matrix row i+1: matrix[i,:]
print("Row 2:",matrix[1,:],sep='\n')
# Access to matrix column j+1: matrix[:,j]
print("Columns 1 and 3:",matrix[:,[0,2]],sep='\n')

# Change row 2
matrix[1,:] = 0
print("Row 2 to zeros:",matrix,sep='\n')

# Change column 3
matrix[:,2] = [-100,100]
print("Column 3 to -100,100:",matrix,sep='\n')

import numpy as np#-------------------------------------------------
matrix1 = np.array([[ 1, 9, -13 ], [ 20, 5, -6 ]])
print("Matrix:",matrix1,sep='\n')
print("Transpose:",matrix1.T,sep='\n')

zeros = np.zeros((2,3))
print("Zeros:",zeros,sep='\n')

# Add a scalar to all elements
matrix2 = zeros + 1
print("Scalar addition:",matrix2,sep='\n')
# Elementwise addition
matrix3 = matrix1 + matrix1
print("Elementwise addition:",matrix3,sep='\n')
# Matrix multiplication
matrix4 = matrix1 * matrix1
print("Matrix multiplication:",matrix4,sep='\n')

import numpy as np#--------------------------------------------------

# force the data-type to be double precision float
matrix = np.array([[ 1, 9, -13 ], [ 20, 5, -6 ]],
                    dtype=np.float64)
print("Matrix:",matrix,sep='\n')

# Element-wise max, row-wise, and column-wise
print("Element-wise max:",matrix.max(),sep='\n')
print("Row-wise max:",matrix.max(axis=0),sep='\n')
print("Column-wise max:",matrix.max(axis=1),sep='\n')

# find all the places where the values are negative
print("Negative elements:",matrix<0,sep='\n')

# set negative elements to zero
matrix[matrix<0] = 0
print("Non-negative values only:",matrix,sep='\n')

import numpy as np#----------------------------------------------------
import pandas as pd

# Construct data-frame for example matrix
df = pd.DataFrame({"col1": [1,20],
                   "col2": [9,5],
                   "col3": [-13,-6]},
                  index=["row1","row2"])
print("Data-Frame:",df,sep='\n',end='\n\n')


# Extract (or set) column/row names
print("Column Names:",df.columns,sep='\n',end='\n\n')
print("Row Names:",df.index,sep='\n',end='\n\n')

# Select a specifc indep. variable(s)
print("Only col2:", df['col2'],sep='\n',end='\n\n')
print("Only col3:",df.col3,sep='\n',end='\n\n')
print("Only col1 and col3:",df[['col1','col3']],sep='\n',end='\n\n')

# Select row1, then row1, col1 and col3
print("Only row1:",df.loc['row1'],sep='\n',end='\n\n')
print("Only row1 & col1 and col3:",
      df.loc['row1',['col1','col3']],sep='\n',end='\n\n')
print("Only row 1:",df[0:1],sep='\n',end='\n\n')
print("Only row 1 & column 1 and column 3:",
      df.iloc[0,[0,2]],sep='\n',end='\n\n')

# New data-frame with rows with col1 > 10
df1=df[df.col1 > 10]
print("Rows with col1 > 10:",df1,sep='\n',end='\n\n')

# Only some of the values...
df1 = df[df > 1]
print("Only some of the values:",df1,sep='\n',end='\n\n')

# Replace the missing values with 0
df1[np.isnan(df1)] = 0
print("NaN replaced by 0s:",df1,sep='\n',end='\n\n')
print("Numpy matrix:",df1.values,sep='\n',end='\n\n')

import numpy as np#--------------------------------------------------------
import pandas as pd

df = pd.read_csv("data.txt",sep='\t')
df.info()
print("Data from data.csv",df,sep='\n',end='\n\n')

# Extract TUMOUR type 1 observations
df1 = df[df.TUMOUR==1]
# Examine gene AA055368
print("TUMOUR 1, gene AA055368",df1['AA055368'],
      sep='\n',end='\n\n')
print("TUMOR 1, gene AA055368, mean & stddev:",
      np.mean(df1['AA055368']), np.std(df1['AA055368']),
      sep='\n',end='\n\n')

# Write out TSV file, no index
df1.to_csv("data-1.txt",sep='\t',index=False)

import numpy as np#-------------------------------------------------------
import pandas as pd

df = pd.read_csv("data.txt",sep='\t')

# Remove TUMOUR column, since it is not a gene
df = df.drop(columns=['TUMOUR'])

# Find genes (columns) with max expression at least 4
highexpress = (df.max()>=4)

# Sum of boolean series/matrix counts TRUEs
print("# of expressed genes:",sum(highexpress))

# Restrict data-frame to these genes
df = df.loc[:,highexpress]

df.info()