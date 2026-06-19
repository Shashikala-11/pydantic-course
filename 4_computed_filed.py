from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,model_validator,computed_field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float # kgs
    height:float # m
    married:bool 
    allergies:List[str]
    contact_details:Optional[Dict[str,str]]=None

    @computed_field
    @property
    def calculate_bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi


def insert_patient_data(patient:Patient):
    print(patient.name,patient.age,patient.allergies,patient.married,patient.calculate_bmi,'-->inserted',sep='\n')


Patient_info={
    'name':'Shashikala',
    'email':'shashikalagupta.suraj@icici.com',
    'age':19,
    'weight':40,
    'height':5,
    'married':False,
    'allergies':['skin'],
    'contact_details':{'phone':'9090909090','emergency':'9090909090'}
    
  
}    

patient1=Patient(**Patient_info) # this step performs the type coercion 
insert_patient_data(patient1)
