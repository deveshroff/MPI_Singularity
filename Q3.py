from mpi4py import MPI
import random
import numpy as np
import matplotlib.pyplot as plt

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

N = 2
matrix = np.random.randint(rank, rank+1, (N, N))

matrix_big = comm.gather(matrix, root = 0)
'''if rank == 0:
	matrix_big = np.random.rand(2*N, 2*N)
	
else:
	comm.send(matrix, dest = 0, tag = 20 + rank)'''
	
#comm.Barrier()

if rank == 0:
	'''matrix_big[0:N,0:N] = matrix
	matrix_big[0:N,N:2*N] = comm.recv(source = 1, tag = 21)
	matrix_big[N:2*N,0:N] = comm.recv(source = 2, tag = 22)
	matrix_big[N:2*N,N:2*N] = comm.recv(source = 3, tag = 23)'''
	matrix_big = np.block([[matrix_big[0], matrix_big[1]],[matrix_big[2], matrix_big[3]]])
	print(matrix_big)
	
	plt.imshow(matrix_big)
	plt.colorbar()
	plt.show()
	
