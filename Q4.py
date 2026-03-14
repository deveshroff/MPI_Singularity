from mpi4py import MPI
import random
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

#Matrix Multiplication 

N = 4
b = 5
c = 3
matrix_A = np.random.rand(N, N) * 0
matrix_B = np.random.rand(N, N) * 0
sum_num = 0
row_mat_mul = []
if rank == 0:
	#matrix_A = np.random.rand(N, N)
	#matrix_B = np.random.rand(N, N)
	matrix_A = np.full((N, b), 1)
	matrix_B = np.full((b,c), 1)
	print(matrix_A)
	print(matrix_B)
	for i in range(1, size):
		comm.send(matrix_A[i, :], dest = i, tag = 10 + i)
		comm.send(matrix_B, dest = i, tag = 20)
	
	
else:
	row = comm.recv(source = 0, tag = 10 + rank)
	matrix = comm.recv(source = 0, tag = 20)
	for i in range(len(matrix[0,:])):
		row_mat_mul.append(np.sum(row*matrix[:,i]))
	
	comm.send(row_mat_mul, dest = 0, tag = 20 + rank)
	

comm.Barrier()

if rank == 0:
	matrix = np.random.rand(len(matrix_A[:,0]), len(matrix_B[0,:])) * 0
	row = matrix_A[0,:]
	for i in range(len(matrix_B[0,:])):
		row_mat_mul.append(np.sum(row*matrix_B[:,i]))
	matrix[0,:] = row_mat_mul
	for i in range(1,size):
		matrix[i, :] = (comm.recv(source = i, tag = 20 + i))
		
	print(matrix)
	
	
	
