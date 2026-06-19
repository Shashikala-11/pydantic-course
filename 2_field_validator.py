from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    married:bool
    allergies:List[str]
    contact_details:Optional[Dict[str,str]]=None

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):

        valid_domains=['hdfc.com','icici.com']

        # abc@gmail.com
        domain_name=value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()
    
    """@field_validator('age',mode='before')  ---> mode = 'before' so the type is str 
     @classmethod 
    def age_validator(cls,value):
        if 0< value< 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100') """  

    @field_validator('age',mode='after') # now using after as mode with int 
    @classmethod 
    def age_validator(cls,value):
        if 0< value< 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')       

def insert_patient_data(patient:Patient):
    print(patient.name,patient.age,patient.allergies,patient.married,'-->inserted')


Patient_info={
    'name':'Shashikala',
    'age':'19',
    'weight':'10',
    'married':False,
    'email':'shashikalagupta.suraj@icici.com',
    'linkdin':'https://www.linkedin.com',
   
    'allergies':['skin']
    
  
}    

patient1=Patient(**Patient_info) # this step performs the type coercion 
insert_patient_data(patient1)