from langchain.tools import tool
from sentence_transformers import SentenceTransformer, util
import pandas as pd
import numpy as np
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

model_embed = SentenceTransformer('all-MiniLM-L6-v2')
llm = ChatGroq(model="llama3-70b-8192")
parser = StrOutputParser()

@tool
def reranker(user_text: str) -> str:
    """
    Predicts the most probable disease using top-k symptom similarity followed by LLM-based reranking.
    """

    df = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\symptom_dataset.csv")
    df = df.dropna(subset=['symptoms', 'disease'])

    df['symptoms'] = df['symptoms'].astype(str).str.lower().str.replace(r'\s*,\s*', ', ', regex=True).str.strip()
    user_text = user_text.lower().strip()

    user_embedding = model_embed.encode(user_text, convert_to_tensor=True)
    symptom_embeddings = model_embed.encode(df['symptoms'].tolist(), convert_to_tensor=True)

    cosine_sim = util.cos_sim(user_embedding, symptom_embeddings)
    top_k_indices = np.argsort(cosine_sim.cpu().numpy().flatten())[::-1][:5]

    top_k = df.iloc[top_k_indices]

    prompt = f"""A patient has the following symptoms: {user_text}

Based on the following disease options and their symptom patterns, pick the most likely match:

"""

    for idx, row in top_k.iterrows():
        prompt += f"- {row['disease']}: {row['symptoms']}\n"

    prompt += "\nGive the name of the most likely disease based on the match.\nJust reply with the disease name only."

    disease = llm.invoke(prompt)
    return disease.strip()
