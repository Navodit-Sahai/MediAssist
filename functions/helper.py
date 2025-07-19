import pandas as pd

sym_des = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\symptom_dataset.csv")
precautions = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\precautions_df.csv")
workout = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\workout_df.csv")
description = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\description.csv")
medications = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\disease_medicines.csv")
diets = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\diets.csv")



def helper(dis):
    desc = description[description['Disease'].str.lower() == dis]['Description']
    desc = " ".join([w for w in desc])

    pre = precautions[precautions['Disease'].str.lower() == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']]
    pre = [col for col in pre.values]

    med = medications[medications['Disease'].str.lower() == dis]['Medicines']
    med = [med for med in med.values]

    return desc,med
    
