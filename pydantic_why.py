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
from pydantic import BaseModel
from typing import List,Dict,Optional

class Patient(BaseModel):

    name:str
    age:int
    # to make optional the inputs we use --> optional[data type ]
    married:Optional[bool]=None # default value is always None
    weight:Optional[float]=None
    allergies:Optional[List[str]]=None
    contact_details:Optional[Dict[str,str]]=None



def insert_patient_data(patient:Patient):
    print(patient.name,patient.age,patient.allergies,patient.married,'-->inserted')


Patient_info={
    'name':'Shashikala',
    'age':19,
  
}    

patient1=Patient(**Patient_info)
insert_patient_data(patient1)