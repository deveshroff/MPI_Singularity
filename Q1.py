from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()


fa = np.array([0 for i in range(10)])

if rank == 0:
	fa = np.array([i for i in range(10)])
fa = comm.bcast(fa, root = 0)
	#comm.send(fa, dest = 1, tag = 11) 
	#comm.send(fa, dest = 2, tag = 11)
if rank == 1:
	#fa = comm.recv(source = 0, tag = 11)
	print(f"fa from 1 is {fa}")	
elif rank == 2:
	#fa = comm.recv(source = 0, tag = 11)
	print(f"fa from 2 is {fa}")
elif rank == 3:
	print(f"fa from 3 is {fa}")
