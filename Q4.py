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
	matrix_A = np.random.rand(N, N)
	matrix_B = np.random.rand(N, N)
	#matrix_A = np.full((N, b), 1)
	#matrix_B = np.full((b,c), 1)
	print(matrix_A)
	print(matrix_B)
	for i in range(1, size):
		comm.send(matrix_A[i, :], dest = i, tag = 10 + i)
	row = matrix_A[0,:]
	for i in range(len(matrix_B[0,:])):
		row_mat_mul.append(np.sum(row*matrix_B[:,i]))	
matrix_B = comm.bcast(matrix_B, root = 0)
	
	
if rank != 0:
	row = comm.recv(source = 0, tag = 10 + rank)
	for i in range(len(matrix_B[0,:])):
		row_mat_mul.append(np.sum(row*matrix_B[:,i]))
	
row_mat_mull = comm.gather(row_mat_mul, root = 0)
	

if rank == 0:
	print(np.shape(row_mat_mull))
	matrix = np.array(row_mat_mull)	
	print(matrix)
	print(np.dot(matrix_A,matrix_B))
	
	
	
