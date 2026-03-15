from mpi4py import MPI
import numpy as np
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

print(f"Rank {rank} reached first barrier")

comm.Barrier()

print(f"Rank {rank} reached second barrier")

comm.Barrier()

print(f"Rank {rank} reached third barrier")
