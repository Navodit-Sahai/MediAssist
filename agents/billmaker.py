from functions.BillGen import extract_medicines_from_report
from functions.BillGen import bill_generator
from pydantic_models import medstate
def billmaker(state:medstate):
    path=state.prescription_path
    d=extract_medicines_from_report(path)
    state.bill_path=bill_generator(d)
    print(state)
    return state
print("bill_done")