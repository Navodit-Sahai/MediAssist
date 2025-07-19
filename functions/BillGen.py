import pandas as pd
import numpy as np
import os
from datetime import datetime
import re


df = pd.read_csv(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\A_Z_medicines_dataset_of_India.csv")

def extract_medicines_from_report(file_path):
    medicines = []
    ans = []

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    start = False
    for line in lines:
        line_stripped = line.strip()
        if "S.No" in line_stripped:
            start = True
            continue
        if start and line_stripped.startswith("-"):
            continue
        if start and line_stripped.startswith("🧪 Recommended Tests"):
            break

        if start:
            medicines.append(line.split('|'))

    for p in medicines:
        stripped_row = [k.strip() for k in p]
        ans.append(stripped_row)

    if ans:
        ans.pop()  

    ans = ans[1:]  
    d = {"medicines": [], "dosage": [], "S.No": []}
    for k in ans:
        if len(k) >= 5:
            d["medicines"].append(k[2])
            d["dosage"].append(k[4])
            d["S.No"].append(k[1])
    return d


def bill_generator(medicines: dict):
    bill_dir = os.path.join(os.getcwd(), "bill")
    os.makedirs(bill_dir, exist_ok=True)

    filename = os.path.join(
        bill_dir, f"bill_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"
    )

    with open(filename, "w", encoding="utf-8") as f:
        def write(text):
            print(text)
            f.write(text + "\n")

        df[['medicine_name', 'dosage']] = df['short_composition1'].str.extract(r'^(.*?)\s*\((.*?)\)$')

        total_price = 0
        write("🧾 Prescription Bill")
        write("--------------------------------------------------------------")
        write(f"{'Medicine':<25} | {'Composition':<30} | {'Dosage':<10} | {'Pack':<20} | {'Price (₹)'}")
        write("-" * 110)

        for med, dose in zip(medicines["medicines"], medicines["dosage"]):
            matches = df[df['short_composition1'].str.contains(med, case=False, na=False) &
                         df['short_composition1'].str.contains(dose, case=False, na=False)]

            if not matches.empty:
                best = matches.loc[matches["price(₹)"].idxmin()]
                price = best['price(₹)']
                total_price += price

                write(f"{med:<25} | {best['short_composition1']:<30} | {dose:<10} | {best['pack_size_label']:<20} | ₹{price:.2f}")
            else:
                write(f"{med:<25} | {'Not found':<30} | {dose:<10} | {'—':<20} | {'—'}")

        write("-" * 110)
        write(f"{'':<95}Total: ₹{total_price:.2f}")

    print(f"✅ Bill saved at: {filename}")
    return filename
