# Pydantic Course Reference

This repository demonstrates why and how to use **Pydantic** for data validation in Python. The example code is implemented in `pydantic_why.py` and shows a simple workflow for defining a schema, parsing raw input data, and using the validated model object.

## Why Pydantic

Pydantic brings reliable, type-safe validation to Python applications by:

- enforcing field types and constraints
- converting compatible input values into correct Python types
- raising `ValidationError` when invalid data is provided
- making downstream code safer and easier to maintain

## Key Concepts

1. **Define a model** with `BaseModel`.
2. **Load raw data** into the model using `Model(**data)`.
3. **Use the validated model object** in your application logic.

### Example model from `pydantic_why.py`

```python
from pydantic import BaseModel
from typing import List, Dict, Optional

class Patient(BaseModel):
    name: str
    age: int
    married: Optional[bool] = None
    weight: Optional[float] = None
    allergies: Optional[List[str]] = None
    contact_details: Optional[Dict[str, str]] = None
```

### Example usage

The file defines a `Patient` model and then creates an instance from raw input data:

```python
Patient_info = {
    'name': 'Shashikala',
    'age': 19,
}

patient1 = Patient(**Patient_info)
insert_patient_data(patient1)
```

This ensures the `patient1` object contains validated fields and can be safely used within application code.

## Validation Flow

```mermaid
flowchart LR
    A[Raw input data] --> B[Patient model validation]
    B --> C{Validation result}
    C -->|Success| D[Validated Patient object]
    C -->|Failure| E[ValidationError]
    D --> F[Application logic]
```

## What the code teaches

- how to declare required and optional fields
- how to use `Optional` and default values
- how Pydantic validates field types automatically
- how to separate validation from application logic

## Run the example

1. Install Pydantic:

```bash
pip install pydantic
```

2. Run the example script:

```bash
python pydantic_why.py
```

## Notes

- Use `Optional[T]` for fields that may be omitted.
- Default values should be set explicitly when a field is not required.
- Pydantic models are useful for request parsing, configuration management, and data ingestion tasks.

For a more detailed course, review the code in `pydantic_why.py` and experiment with invalid input to see `ValidationError` behavior.
