from langgraph.graph import StateGraph
from pydantic_models import medstate, Person
from agents.predictor import press_inp
from agents.prescription import output
from agents.billmaker import billmaker
# Build the graph
graph_builder = StateGraph(medstate)
graph_builder.add_node("get_prediction", press_inp)
graph_builder.add_node("make_prescription", output)
graph_builder.add_node("make_bill",billmaker)
graph_builder.set_entry_point("get_prediction")
graph_builder.add_edge("get_prediction", "make_prescription")
graph_builder.add_edge("make_prescription","make_bill")
graph_builder.set_finish_point("make_bill")
graph = graph_builder.compile()

person = Person(
    name="Sneha Rao",
    age=27,
    gender="Female",
    history="No prior chronic illness",
    weight=60
)

state = medstate(
    person=person,
    symptoms="burning sensation during urination, frequent urge to urinate, lower abdominal pain",
    summary=None,
    prescription_path=None,
    bill_path=None
)
result = graph.invoke(state)