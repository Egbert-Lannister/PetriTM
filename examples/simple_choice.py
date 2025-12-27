from collections import Counter
from core.transition import Transition
from encoding.encoder import unary_encoder
from encoding.decoder import unary_decoder
from tm.add_one_tm import add_one_tm
from tm.double_tm import double_tm

t_add1 = Transition(
    tid="t_add1",
    input_arcs={"P_in": Counter({"1": 1})},
    output_places=["P_out"],
    tm=add_one_tm,
    encoder=unary_encoder,
    decoder=unary_decoder
)

t_double = Transition(
    tid="t_double",
    input_arcs={"P_in": Counter({"1": 1})},
    output_places=["P_out"],
    tm=double_tm,
    encoder=unary_encoder,
    decoder=unary_decoder
)
