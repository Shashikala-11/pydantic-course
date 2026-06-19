# Pydantic: Data Validation and Schema Definition in Python

**A comprehensive professional course on runtime data validation, type safety, and model-driven development using Pydantic v2**

---

## Table of Contents

1. [Overview](#overview)
2. [Learning Outcomes](#learning-outcomes)
3. [Course Structure](#course-structure)
4. [Prerequisites](#prerequisites)
5. [Installation & Setup](#installation--setup)
6. [Module Descriptions](#module-descriptions)
7. [Core Concepts](#core-concepts)
8. [Industry Applications](#industry-applications)
9. [Best Practices](#best-practices)
10. [Quick Start Guide](#quick-start-guide)
11. [References](#references)

---

## Overview

Pydantic is a Python library that provides runtime type validation and serialization using Python type annotations. This course demonstrates practical patterns for building robust, maintainable applications with data validation at the core of application architecture.

**Key Characteristics:**
- **Type-Safe**: Leverages Python's type hint system for compile-time and runtime validation
- **Performance**: Optimized C-based validation engine for rapid data processing
- **Developer Experience**: Clear error messages and intuitive API design
- **Production-Ready**: Used by organizations including OpenAI, Uber, Spotify, and Microsoft

---

## Learning Outcomes

Upon completing this course, you will be able to:

- ✓ Design and implement data models using Pydantic's `BaseModel` class
- ✓ Apply field-level validation constraints using `Field` and `field_validator`
- ✓ Implement cross-field validation logic with `model_validator` decorators
- ✓ Create computed/derived fields using property decorators
- ✓ Design hierarchical data structures using nested models
- ✓ Serialize and deserialize models to/from JSON and Python dictionaries
- ✓ Understand validation modes and execution flow
- ✓ Apply Pydantic patterns to real-world scenarios (APIs, databases, configurations)

---

## Course Structure

### Learning Path Architecture

```
Foundation (Module 1)
    ↓
Field-Level Validation (Module 2)
    ↓
Model-Level Validation (Module 3)
    ↓
Derived Fields & Composition (Modules 4-5)
    ↓
Serialization & Export (Module 6)
```

---

## Prerequisites

**Required Knowledge:**
- Python 3.8+ proficiency
- Understanding of type hints and Python typing module
- Familiarity with decorators and class-based programming
- Basic knowledge of data structures and algorithms

**Recommended Knowledge:**
- REST API concepts
- JSON data format
- Database schema design
- Software design patterns

---

## Installation & Setup

### Step 1: Create Virtual Environment

```bash
# Windows
python -m venv myenv
myenv\Scripts\activate

# macOS/Linux
python3 -m venv myenv
source myenv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**Package Specifications:**
- `pydantic>=2.0.0` - Core validation framework
- `pydantic[email]` - Email validation extension

### Step 3: Verify Installation

```bash
python -c "import pydantic; print(pydantic.__version__)"
```

---

## Module Descriptions

### Module 1: Fundamentals & Motivation [1_pydantic_why.py]

**Objective**: Understand the problem domain and Pydantic's solution architecture

**Topics Covered:**
- Type coercion and automatic type conversion
- Runtime validation vs static type checking
- The `BaseModel` class and model instantiation
- Required vs optional fields using `Optional` type hints
- Default values and field initialization
- `Field` descriptors for metadata and constraints
- Email validation and URL validation extensions
- Strict mode to prevent implicit type coercion

**Key Patterns:**
```python
# Type-safe model definition with metadata
from pydantic import BaseModel, EmailStr, Field
from typing import Annotated, Optional

class Patient(BaseModel):
    name: Annotated[str, Field(title='Name', description='Full name')]
    age: int
    email: EmailStr  # Email validation
    weight: float = Field(gt=0, strict=True)  # Constraints
    married: Optional[bool] = None  # Optional field
```

**Learning Activities:**
- Compare unvalidated vs validated function parameters
- Experiment with invalid data and observe ValidationError
- Explore automatic type coercion behavior

---

### Module 2: Field-Level Validation [2_field_validator.py]

**Objective**: Implement per-field validation logic using decorators

**Topics Covered:**
- The `field_validator` decorator
- Validator execution modes: `before` and `after` (with respect to type coercion)
- Validator chaining and dependency ordering
- Field transformations in validators
- Domain-specific validation (email domain restrictions, pattern matching)
- Error handling and custom validation messages

**Key Patterns:**
```python
from pydantic import field_validator

class Patient(BaseModel):
    email: EmailStr
    age: int
    
    @field_validator('email')
    @classmethod
    def validate_email_domain(cls, value):
        valid_domains = ['company.com', 'example.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError(f'Email domain {domain} not allowed')
        return value
    
    @field_validator('age', mode='after')
    @classmethod
    def validate_age_range(cls, value):
        if not 0 < value < 150:
            raise ValueError('Age must be between 0 and 150')
        return value
```

**Learning Activities:**
- Implement domain-specific validators
- Understand execution order with different modes
- Create field transformations (e.g., normalization)

---

### Module 3: Model-Level Validation [3_model_validator.py]

**Objective**: Implement cross-field validation and complex business logic

**Topics Covered:**
- The `model_validator` decorator
- Cross-field dependencies and validation
- Business rule enforcement at model level
- Conditional validation based on field combinations
- The complete validation lifecycle

**Key Patterns:**
```python
from pydantic import model_validator

class Patient(BaseModel):
    age: int
    contact_details: Optional[Dict[str, str]] = None
    
    @model_validator(mode='after')
    def validate_emergency_contact(self):
        # Business rule: Senior citizens must have emergency contact
        if self.age > 60 and 'emergency' not in self.contact_details:
            raise ValueError(
                'Patients over 60 must provide emergency contact'
            )
        return self
```

**Real-World Applications:**
- Enforce business constraints across multiple fields
- Implement complex authorization rules
- Validate data consistency and referential integrity

---

### Module 4: Computed Fields [4_computed_filed.py]

**Objective**: Implement derived/calculated properties

**Topics Covered:**
- The `computed_field` decorator
- Lazy computation and performance considerations
- Property-based calculations
- Serialization behavior of computed fields
- Use cases: BMI, financial calculations, derived metrics

**Key Patterns:**
```python
from pydantic import computed_field

class Patient(BaseModel):
    weight: float  # kg
    height: float  # m
    
    @computed_field  # type: ignore
    @property
    def bmi(self) -> float:
        """Body Mass Index calculation"""
        return round(self.weight / (self.height ** 2), 2)
```

**Learning Activities:**
- Design computed properties with proper type hints
- Understand when to use computed vs stored fields
- Explore serialization options for derived data

---

### Module 5: Nested Models & Composition [5_nested_models.py]

**Objective**: Design complex hierarchical data structures

**Topics Covered:**
- Model composition and object-oriented design
- Nested model instantiation and validation
- Recursive model definitions
- Type safety in complex hierarchies
- Breaking down domain objects into cohesive models

**Key Patterns:**
```python
class Address(BaseModel):
    city: str
    state: str
    postal_code: str

class Patient(BaseModel):
    name: str
    age: int
    address: Address  # Nested model
    
# Nested instantiation
address = Address(city='New York', state='NY', postal_code='10001')
patient = Patient(name='John', age=30, address=address)
```

**Architectural Benefits:**
- Separation of concerns
- Reusable model definitions
- Clear data structure contracts
- Testability and maintainability

---

### Module 6: Serialization & Export [6_serialization.py]

**Objective**: Convert models to portable formats for storage and transmission

**Topics Covered:**
- Serialization to Python dictionaries (`model_dump`)
- JSON serialization (`model_dump_json`)
- Field inclusion/exclusion strategies
- Handling of unset fields
- Custom serialization logic
- Use cases: API responses, database storage, file persistence

**Key Patterns:**
```python
patient = Patient(name='John', age=30, address=address)

# To Python dict
data_dict = patient.model_dump()

# To JSON string
json_string = patient.model_dump_json()

# Selective serialization
api_response = patient.model_dump(
    include=['name', 'age'],  # Include only these fields
    exclude_unset=True  # Exclude fields not explicitly set
)
```

**Industry Applications:**
- REST API response formatting
- Database persistence
- Event streaming and messaging
- Configuration file generation

---

## Core Concepts

### Data Validation Pipeline

```mermaid
graph TD
    A["Raw Input Data<br/>(dict, JSON)"] 
    --> B["Type Coercion<br/>(if enabled)"]
    --> C["Field Validators<br/>(mode='before')"]
    --> D["Field Type Checking"]
    --> E["Field Validators<br/>(mode='after')"]
    --> F["Model Validators"]
    --> G{Valid?}
    G -->|Yes| H["Validated Model Instance"]
    G -->|No| I["ValidationError<br/>(with details)"]
```

### Type System Integration

| Feature | Purpose | Example |
|---------|---------|---------|
| `Required Fields` | Enforce mandatory data | `name: str` |
| `Optional Fields` | Allow missing data | `age: Optional[int] = None` |
| `Default Values` | Provide fallbacks | `status: str = 'active'` |
| `Union Types` | Allow multiple types | `value: Union[int, str]` |
| `Annotated` | Attach metadata | `Annotated[str, Field(...)]` |

### Validation Modes

- **`mode='before'`**: Validation runs before type coercion (useful for pre-processing)
- **`mode='after'`**: Validation runs after type coercion (default, validates typed data)

---

## Industry Applications

### 1. **API Request/Response Validation**
```python
# FastAPI integration
@app.post("/patients/")
async def create_patient(patient: Patient):
    # Automatic validation and error handling
    return {"status": "created", "patient": patient}
```

### 2. **Configuration Management**
```python
class DatabaseConfig(BaseModel):
    host: str
    port: int = 5432
    username: str
    password: str = Field(...)  # Sensitive data
    
config = DatabaseConfig.model_validate_json(config_file.read())
```

### 3. **Data Pipeline Ingestion**
```python
# ETL workflows
for raw_record in data_source:
    try:
        validated_record = Patient(**raw_record)
        database.insert(validated_record)
    except ValidationError as e:
        error_logger.log(e.json())
```

### 4. **Machine Learning Data Preparation**
```python
class TrainingDatapoint(BaseModel):
    features: List[float]
    label: int
    
# Ensures data quality before model training
dataset = [TrainingDatapoint(**record) for record in raw_data]
```

### 5. **Database ORM Integration**
```python
# Validate before persistence
user = User(email='user@example.com', age=25)
db.session.add(user.model_dump())
db.session.commit()
```

---

## Best Practices

### 1. **Explicit Field Definitions**
```python
# ✓ Good: Clear, documented fields
class User(BaseModel):
    email: EmailStr = Field(description='User email address')
    age: int = Field(gt=0, le=150, description='Age in years')
    
# ✗ Avoid: Unclear types and constraints
class User(BaseModel):
    email: str
    age: int
```

### 2. **Use Type Hints Consistently**
```python
# ✓ Good: All fields have explicit types
def process_patient(patient: Patient) -> bool:
    return len(patient.name) > 0

# ✗ Avoid: Missing type hints
def process_patient(patient):
    return len(patient.name) > 0
```

### 3. **Validate Early, Fail Fast**
```python
# ✓ Good: Validate at entry point
@app.post("/data")
def handle_data(raw_data: dict):
    validated = MyModel(**raw_data)  # Fails immediately if invalid
    return process(validated)

# ✗ Avoid: Deferring validation
def handle_data(raw_data: dict):
    return process(raw_data)  # May fail later with unclear errors
```

### 4. **Separate Validation from Business Logic**
```python
# ✓ Good: Validation in model, logic in service
class Patient(BaseModel):
    age: int = Field(gt=0)

class PatientService:
    def get_senior_patients(self, patients: List[Patient]):
        return [p for p in patients if p.age >= 65]
```

### 5. **Document Constraints Clearly**
```python
# ✓ Good: Self-documenting constraints
class CreditCard(BaseModel):
    cvv: str = Field(regex=r'^\d{3,4}$', description='3-4 digit security code')
    expiry: str = Field(regex=r'^\d{2}/\d{2}$', description='MM/YY format')
```

---

## Quick Start Guide

### Running Individual Modules

```bash
# Activate virtual environment
myenv\Scripts\activate  # Windows

# Run modules sequentially
python 1_pydantic_why.py
python 2_field_validator.py
python 3_model_validator.py
python 4_computed_filed.py
python 5_nested_models.py
python 6_serialization.py
```

### Common Commands

```bash
# Validate imports are working
python -c "from pydantic import BaseModel; print('✓ Pydantic installed')"

# Run with verbose output
python -u 1_pydantic_why.py

# Check Python version compatibility
python --version  # Ensure Python 3.8+
```

### Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: pydantic` | Run `pip install pydantic` |
| ValidationError messages unclear | Check `error.json()` for detailed information |
| Type coercion not working | Verify `strict=False` in Field (default behavior) |
| Email validation failing | Ensure `pydantic[email]` is installed |

---

## References

### Official Documentation
- [Pydantic v2 Documentation](https://docs.pydantic.dev/latest/)
- [Python Type Hints PEP 484](https://www.python.org/dev/peps/pep-0484/)
- [Pydantic GitHub Repository](https://github.com/pydantic/pydantic)

### Key Concepts
- Runtime type validation and schema definition
- Data serialization and deserialization patterns
- Business rule enforcement in data models
- Integration with web frameworks (FastAPI, Django, Flask)

### Further Learning
- Advanced: Custom validators and serializers
- Advanced: Performance optimization with Pydantic v2
- Advanced: Integration with SQLAlchemy and ORMs
- Advanced: Building data pipelines and ETL workflows

---

**Course Version**: 2.0 (Pydantic v2)  
**Last Updated**: 2024  
**Difficulty Level**: Intermediate

# field_validater:

- many times we get different types of input to get specific patterns or validated inputes we use field_validator.
- field_validator validates only single field at a time.
- it operates in two modes 'before' and 'after'
- in 'before' mode it considers input before type coercion.
- in 'after' mode it considers input after type coercion.

# model_validator :

- the model_validator validates multiple fields at a time.
- for example if we want that patient aged 60 or above should have an emergency contact number also then it has two fields for the patient for validation so we'll use model_validator.

# Computed Field :

- Field computed dynamically from existing fields.

# Nested Field :

- to break complex data fields into subfields we create sub classes.
- better organization of related data (eg., vitas, address, insurance)
- Reusability:  Easier for developers and API consumers to understand
- validation : Nested models are validated automatically- no extra work needed 

# Serialization
