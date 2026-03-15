from mpi4py import MPI
import random
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

N = 2
matrix = np.random.rand(2*N, 2*N) * 0
min_mat = []
max_mat = []
avg_mat = 0

if rank == 0:
	matrix = np.random.rand(2*N, 2*N)
	print(matrix)
	chunks = np.split(matrix, 4)
	#comm.send(matrix[:N,N:2*N], dest = 1, tag = 12)
	#comm.send(matrix[N:2*N,0:N], dest = 2, tag = 13)
	#comm.send(matrix[N:2*N,N:2*N], dest = 3, tag = 14)
else:
	chunks = None
	#matrix = comm.recv(source = 0, tag = 11 + rank)
matrix = comm.scatter(chunks, root = 0)	
min_mat = np.min(matrix)
max_mat = np.max(matrix)
avg_mat = np.mean(matrix)
	
	#comm.send(min_mat, dest = 0, tag = 20 + rank)
	#comm.send(max_mat, dest = 0, tag = 30 + rank)
	#comm.send(avg_mat, dest = 0, tag = 40 + rank)

#comm.Barrier()
min_mat = comm.gather(min_mat, root = 0)
max_mat = comm.gather(max_mat, root = 0)
avg_mat = comm.allreduce(avg_mat, op = MPI.SUM)

if rank == 0:
	'''min_mat.append(np.min(matrix))
	max_mat.append(np.max(matrix))
	avg_mat = np.mean(matrix)
	
	for i in range(1,size):
		min_mat.append(comm.recv(source = i, tag = 20 + i))
		max_mat.append(comm.recv(source = i, tag = 30 + i))
		avg_mat += (comm.recv(source = i, tag = 40 + i))'''
									
	print(min(min_mat))
	print(max(max_mat))
	print(avg_mat/4)

