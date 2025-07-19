from pydantic import BaseModel,Field
from typing import Optional
class Person(BaseModel):
    name: str= Field(...,description="Name of the patient")
    age: int = Field(..., description="Age of the patient in years")
    gender: str = Field(..., description="Gender of the patient (e.g., 'male', 'female', 'other')")
    history: Optional[str] = Field(default=None, description="Previous medical history of the patient")
    weight:float=Field(...,description="Weight of the person in kg")


class response(BaseModel):
    symptoms: str = Field(..., description="A comma-separated list of symptoms reported by the patient, e.g. 'fever, cough, fatigue'")
    disease:str=Field(...,description="predicted disease and its description with short hinted symptoms")
    med:str=Field(...,description="A comma-seperated list of prescribed medicines")

class medstate(BaseModel):
    symptoms: str = Field(..., description="Comma-separated symptoms reported by the user, e.g., 'fever, cough, headache'")
    prescription_path: Optional[str] = Field(
        default=None,
        description="Path where the generated prescription report will be saved, set after generation."
    )
    person: Person = Field(..., description="Personal details like age, gender, and history")
    bill:Optional[str]=Field(
        default=None,
        description="bill of the medicines"
    )
    summary:Optional[response]=Field(default=None,description="summary generated of predicted disease and medicines")
    bill_path: Optional[str] = Field(
        default=None,
        description="Path where the generated medical bills will be saved, set after generation."
    )
    