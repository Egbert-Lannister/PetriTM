from core.marking import Marking
from core.petri_net import PetriNet
from examples.simple_choice import t_add1, t_double

M0 = Marking()
M0.add("P_in", "1", 4)

net = PetriNet(
    places=["P_in", "P_out"],
    # transitions=[t_add1, t_double],
    transitions=[t_double],
    initial_marking=M0
)

print("Enabled transitions:")
for t in net.enabled_transitions():
    print("-", t.tid)

chosen = net.step()
print("\nFired transition:", chosen.tid)
print("New marking:", net.marking.tokens)
