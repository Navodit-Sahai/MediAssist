from functions.helper import helper
from functions.predictionSystem import tell
from langchain.tools import tool
@tool
def final_pre(symptoms:str)->str:
    """
    Predict the most likely disease based on user symptoms and provide relevant medical details.

    Parameters:
        symptoms (str): A comma-separated string of symptoms reported by the user, e.g., 'fever, headache, nausea'.

    Returns:
        str: A formatted medical response containing the predicted disease, its description, and commonly prescribed medicines.
    """
    disease = tell(symptoms)
    desc,med = helper(disease)
    
    data = {
        "disease": disease,
        "desc": desc,
        "med": med
    }

    text = (
        f"The predicted disease is {data['disease']}. "
        f"Description of the disease: {data['desc']}. "
        f"Some commonly prescribed medicines for it are: {data['med']}."
    )
    return text

print("predicted")