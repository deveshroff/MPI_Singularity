from mpi4py import MPI
import numpy as np
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()
total_inside = 0
final_pi = 0
# Define my task partition function.
def point_partition(npoints, size, rank):
	base = npoints // size # Load balance check
	rem = npoints % size # If rem /= 0, load imbalance.
	if rank < rem:
		start = rank * (base + 1)
		end = start + (base + 1)
	else:
		start = rem * (base + 1) + (rank - rem) * base
		end = start + base
	return start, end

total_points = 1000000
# Divide task
start, end = point_partition(total_points, size, rank)
local_points = end - start
# Monte Carlo Simulation
#np.random.seed(0) # Seed generation.
inside = 0
for i in range(local_points):
	x = np.random.uniform(-1, 1) # random points (x,y) inside the square
	y = np.random.uniform(-1, 1)
	if x**2 + y**2 <= 1:
		inside += 1 # random points (x,y) inside the circle
# Local estimate
local_pi = 4 * inside / local_points
# Synchronize
comm.Barrier()

# Print individual processor results
for r in range(size):
	if r == rank:
		print(f"\n[Processor {rank}]")
		print(f"Points processed : {local_points}")
		print(f"Points in circle : {inside}")
		print(f"Local π estimate : {local_pi}")

comm.Barrier()
# Collect results on root processor
#total_inside = comm.reduce(inside, op = MPI.SUM, root = 0) # collectove communication
if rank == 0:
	total_inside = inside
	for p in range(1, size):
		recv_inside = comm.recv(source=p, tag=200)
		total_inside += recv_inside #summing number of points inside circle from all proc
	final_pi = 4 * total_inside / total_points
	print("\n=================================")
	print("Final Result")
	print("Total Points :", total_points)
	print("Points inside circle :", total_inside)
	print("Estimated π =", final_pi)
	print("=================================")
else:
	comm.send(inside, dest=0, tag=200)

	
	
	
