from functions.prescreption_generator import generate_prescription_report
from pydantic_models import medstate
from pydantic_models import response

def output(state: medstate):
    person = state.person
    pred = state.summary
    file = generate_prescription_report(person=person,pred=pred)
    state.prescription_path=file
    print("✅ Prescription saved at:", file)
    return state  

print("prescription_done")


