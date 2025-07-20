from datetime import datetime
from langchain.prompts import PromptTemplate
from langchain_tavily import TavilySearch
from functions.llm import model
import os
from pydantic_models import Person
from pydantic_models import response
from dotenv import load_dotenv
load_dotenv()

def generate_prescription_report(person: Person, pred: response, diet: str = None, tests=None):
    template ="""
    You are an AI doctor working at NAV:AI HOSPITAL AND MEDICINARY CENTER, LUCKNOW.

    You are provided:
    - Patient name: {name}
    - Age: {age}
    - Gender: {gender}
    - Previous medical history: {history}
    - Reported symptoms: {symptoms}
    - Predicted disease: {disease}
    - Initial medicines prescribed: {med}
    - Weight:{weight}

    Your Tasks:
    1. Based on symptoms, disease and patient history — determine if additional **medicines or tests** should be prescribed.
    2. If yes, suggest **new medicine names with frequency**.
    - You can use Tavily Search (mentally) to look up frequency and usage if needed.
    3. You have to decide the proper and safe dosage of that medicine according to the user's age,gender,weight and previous medical history
    3. Return the full final prescription report in the following exact format:

    🏥 NAV:AI HOSPITAL AND MEDICINARY CENTER, LUCKNOW  
    ============================================================  
    Doctor: Dr. NAVODIT SAHAI, MD (AI Medicine & Diagnostics)  
    Reg. No.: UP-REG/AI-HOSP/2025                         Date: {date_today}

    🧍‍ Patient Details  
    ---------------------  
    - Name: {name}  
    - Age / Gender: {age} / {gender}
    - Weight(in Kg): {weight} kg
    - Previous History: {history}  
    - Symptoms: {symptoms}

    🩺 Probable Diagnosis  
    ------------------------  
    - Condition: {symptoms} 
    - Prognosis: {disease}

    You MUST include **at least two real medicines** based on the symptoms and patient history.  
    Use this **exact markdown table format**, and do NOT leave it empty. 
    💊 Prescription - Medications  
    -------------------------------  
    | S.No | Medicine Name       | Frequency                     |  Dosage(mg)      |
    |------|---------------------|-------------------------------|------------------|
    | 1    | ...                 | ...                           |  ...             |
    | 2    | ...                 | ...                           |  ...             |

    🧪 Recommended Tests / Scans  
    -------------------------------  
    - ...  
    - ...

    🥗 Dietary Recommendations  
    ----------------------------  
    - Avoid oily/spicy food  
    - Drink 2–3 liters water daily  
    - Include fruits and light food  

    ⚠️ Precautions  
    ----------------  
    - Complete full medication course  
    - Take proper rest  
    - Reconsult if symptoms persist  
    - Avoid self-medication  

    Digitally Authenticated by NAV:AI Hospital System  
    Doctor Signature: Dr. Navodit Sahai 🖊️  
    Date: {date_today}  
    ============================================================
    """
    prompt = PromptTemplate(template=template, input_variables=["name", "age", "gender", "history", "symptoms", "disease", "med", "date_today", "weight"])
    query = prompt.format(
        name=person.name,
        age=person.age,
        gender=person.gender,
        history=person.history,
        symptoms=pred.symptoms,
        disease=pred.disease,
        med=pred.med,
        date_today=datetime.now().strftime("%d-%m-%Y"),
        weight=person.weight,
    )
    date_today = datetime.now().strftime("%d-%m-%Y")
    search = TavilySearch(max_results=2)
    agent_with_tools = model.bind_tools([search])
    ans = agent_with_tools.invoke(query)

    final_output = ans.content if hasattr(ans, "content") else str(ans)

    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/prescription_{person.name.replace(' ', '_')}_{date_today}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(final_output)

    print(f"✅ Prescription saved at: {filename}")
    return filename
print("working_report")