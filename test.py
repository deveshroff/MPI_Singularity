from mpi4py import MPI
import random

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()
#print("Hello World!")

a = random.randint(0,4)
print(a)
print(f"Hello I am process {rank} of {size}")
