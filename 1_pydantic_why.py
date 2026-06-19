###############     METHOD 01   #######################
'''
# def insert_patient_data(name,age): # without type specification
def insert_patient_data(name:str,age:int): # using type hunting
    print(name,age,"-->inserted into database",sep='\n')

insert_patient_data('shashikala','Nineteen') # without type specification mistake may happen
insert_patient_data('shashikala','30') # using type hunting mistake may happen

###############     METHOD 02    #######################

def insert_patient_data(name:str,age:int): # using type hunting
    if type(name)==str and type(age)==int:
        print(name,age,"-->inserted into database",sep='\n')
    else:
        raise TypeError('Incorrect data type')    

# insert_patient_data('shashikala','Nineteen') #--> gives error 
insert_patient_data('shashikala',19) 

'''
from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name:Annotated[str,Field(title='Name:',description='Enter your name',examples=['Shashikala','alhiks'])]
    age:int
    email:EmailStr
    linkdin:AnyUrl
    weight:float=Field(gt=0,strict=True)
    # to make optional the inputs we use --> optional[data type ]
    married:Annotated[bool,Field(default=None,description='is the patient married?')] # default value is always None
   
    allergies:Annotated[Optional[List[str]],Field(max_length=1)]
    contact_details:Optional[Dict[str,str]]=None



def insert_patient_data(patient:Patient):
    print(patient.name,patient.age,patient.allergies,patient.married,'-->inserted')


Patient_info={
    'name':'Shashikala',
    'age':19,
    'email':'shashikalagupta.suraj@gmail.com',
    'linkdin':'https://www.linkedin.com',
    'weight':10,
    'allergies':['skin']
  
}    

patient1=Patient(**Patient_info)
insert_patient_data(patient1)