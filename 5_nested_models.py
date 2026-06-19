from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str
    pin:str

class Patient(BaseModel):
    name:str
    gender:str
    age:int
    # address:"house no 2,sec 66, gurgaon, haryana, 1111" # a complex data type --> create another class for address.
    address:Address

address_dict={
    'city':'gurgaon',
    'state':'haryana',
    'pin':'1111'
}    

addr1=Address(**address_dict)

patient_dict={'name':'Shashikala','gender':'female','age':19,'address':addr1}

patient1=Patient(**patient_dict)

print(patient1.name,patient1.age,patient1.gender,patient1.address.city,patient1.address.state,sep='\n')