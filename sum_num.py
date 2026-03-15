from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Define my add function.
def add(ini,fin):
	result = 0
	for i in range(ini,fin+1):
		result = result + i
	return result
# Divide task equally among processors.
local_ini = 1 + rank*int(100/size)
local_fin = local_ini + int(100/size) - 1
# Now perform addition and store the result in ires.
ires = add(local_ini,local_fin)
'''#Synchronize
comm.Barrier()

itag = 11
itemp = 0
if rank == 0:
	itot = ires
	for p in range(1,size): # Loop on all processors except rank=0.
		itemp = comm.recv(source=p, tag=itag)
		itot = itot + itemp
else :
	comm.send(ires, dest=0, tag=itag)
#Synchronize again
comm.Barrier()'''
itot = comm.reduce(ires, op=MPI.SUM, root=0) #collective communication (dont need to synchronize)
# Now print the final result from rank=0 processor.
if rank == 0:
	print("Total sum", itot)
