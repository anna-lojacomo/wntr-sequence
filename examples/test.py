import wntr
from wntr.network.io import read_inpfile

wn = read_inpfile("/home/anna/projects/wntr/wntr-examples/examples/networks/Net3.inp")

pipe = list(wn.pipe_name_list)[0]
wn.get_link(pipe).initial_status = 0

sim = wntr.sim.EpanetSimulator(wn)
results = sim.run_sim()

print(results.node["pressure"].head())
