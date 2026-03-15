from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()


fa = 0.0
fb = 0.0

if rank == 0:
	fa = 2.0
	fb = 3.0
	'''comm.send(fa, dest = 1, tag = 11) #tag can be any arbitary number
	comm.send(fb, dest = 1, tag = 12)
	comm.send(fa, dest = 2, tag = 11)'''
	
comm.bcast(fa
elif rank == 1:
	#fa = comm.recv(source = 0, tag = 11) #make sure send and recv destinations and tag are the same
	#fb = comm.recv(source = 0, tag = 12)
	print(f"fa, fb from 1 is {fa},{fb}")	
elif rank == 2:
	#fa = comm.recv(source = 0, tag = 11)
	print(f"fa from 2 is {fa}")
elif rank == 3:
	print(f"fa from 3 is {fa}")
	
	
