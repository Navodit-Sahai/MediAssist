import pandas as pd
import numpy as np
from langchain.tools import tool
from sentence_transformers import SentenceTransformer, util
import torch


model = SentenceTransformer('all-MiniLM-L6-v2')

@tool
def tell(user_text: str = "Comma-separated symptoms like 'fever, cough, fatigue'"):
    """
    Predict the most likely disease based on the user's symptom description.
    """

    df = pd.read_csv(r'C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\symptom_dataset.csv')
    df = df.dropna(subset=['symptoms', 'disease'])

    df['symptoms'] = df['symptoms'].astype(str).str.lower()
    df['symptoms'] = df['symptoms'].str.replace(r'\s*,\s*', ', ', regex=True).str.strip()

    user_text = user_text.lower().strip()
    user_symptoms = ', '.join(sorted([s.strip() for s in user_text.split(',')])) 

    user_embedding = model.encode(user_symptoms, convert_to_tensor=True)
    symptom_embeddings = model.encode(df['symptoms'].tolist(), convert_to_tensor=True)


    cosine_sim = util.cos_sim(user_embedding, symptom_embeddings)
    cosine_sim_np = cosine_sim.cpu().numpy().flatten()

    max_sim = np.max(cosine_sim_np)
    max_index = np.argmax(cosine_sim_np)


    if max_sim < 0.55:
        return {
            "predicted_disease": None,
            "matched_symptom_pattern": None,
            "similarity_score": round(float(max_sim), 4),
            "message": "No confident prediction found. Please provide more or clearer symptoms."
        }
    print("predictionSystem: ",df.iloc[max_index]['disease'])
    return {
        "predicted_disease": df.iloc[max_index]['disease'],
        "matched_symptom_pattern": df.iloc[max_index]['symptoms'],
        "similarity_score": round(float(max_sim), 4)
    }
