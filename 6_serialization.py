from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str
    pin:str

class Patient(BaseModel):
    name:str
    gender:str
    age:int=None
    address:Address

address_dict={
    'city':'gurgaon',
    'state':'haryana',
    'pin':'1111'
}    

addr1=Address(**address_dict)

patient_dict={'name':'Shashikala','gender':'female','address':addr1} # here i put age field value none and forgot to add here in the dict , now if we wanna print values of this set dict then  we'll se exclude_unset=True

patient1=Patient(**patient_dict)

# print(patient1.name,patient1.age,patient1.gender,patient1.address.city,patient1.address.state,sep='\n')
temp=patient1.model_dump()
print(temp) # dict
print(type(temp)) 

print(patient1.model_dump_json())  # json

#  TO INCLUDE SPECIFIC FIELDS
temp=patient1.model_dump(include=['name','age','gender'])
print("Inclusion Example-->",temp)

# TO EXCLUDE SPECIFIC FIELDS
temp=patient1.model_dump(exclude=['age','address'])
print('Exclusion Example--->',temp)

#  TO EXCLUDE UNSET VALUES
temp=patient1.model_dump(exclude_unset=True)
print('Exclude Unset-->',temp)
