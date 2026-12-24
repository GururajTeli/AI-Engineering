# Pydantic Basics

Learning examples for data validation with Pydantic, from plain Python checks to structured output with Gemini.

## Files

| File | What it shows |
|---|---|
| `pydantic_course.py` | Manual validation without Pydantic |
| `pydantic_courseX.py` | `BaseModel`, `Field`, `date`, `List`, `Literal`, `Optional` |
| `pydantic_gemini.py` | Gemini structured output using a Pydantic schema |

## What is Pydantic and why do we need it?

Python type hints are not enforced at runtime. Pydantic reads them and validates data when an object is created, so you don't have to write `if` checks by hand.

`pydantic_course.py` shows the manual way. It calls `Addition(10, -1)`, so it **raises `ValueError` on purpose**.

## BaseModel and data models

A model is a class that inherits from `BaseModel`. Each annotated attribute is a field.

```python
class AdditionSchema(BaseModel):
    No1: int
    No2: int = Field(gt=0)   # must be greater than 0
    category: Optional[Literal["Electronics", "Furniture"]] = None
```

## Data type validation

By default Pydantic converts compatible values: `"10"` becomes `10`, while `"ten"` raises an error. To reject conversion, use `Field(strict=True)` or `model_config = ConfigDict(strict=True)`.

## Date and datetime validation

`order_date: date` turns the string `"2026-12-24"` into a `date` object. `datetime` works the same way for values such as `"2026-12-24T10:30:00"`.

## Custom validators

Use `@field_validator` for rules that `Field()` can't express. (Example only, not in the scripts.)

```python
from pydantic import BaseModel, field_validator

class Product(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("name cannot be blank")
        return value.strip()
```

## Handling validation errors

Invalid data raises `ValidationError`, which lists every failing field. (Example only, not in the scripts.)

```python
from pydantic import ValidationError

try:
    Product(name="   ")
except ValidationError as e:
    print(e.errors())
```

## Using Pydantic with LLMs

LLMs return free-form text, which is hard to use in code. A Pydantic model describes the shape you expect.

## Structured output with Gemini

`pydantic_gemini.py` passes the model as the response schema:

```python
class QuerySchema(BaseModel):
    query: str      # generated SQL
    question: str   # original question

config = types.GenerateContentConfig(
    response_mime_type="application/json",
    response_schema=QuerySchema,
)
```

## Converting AI responses into structured data

The script parses the JSON text into a dictionary with `json.loads`. To also validate it and get a typed object:

```python
result = QuerySchema.model_validate_json(response.text)
print(result.query)
```

Valid structure does not mean correct or safe SQL, so review it before running it.

## Setup

```bash
pip install pydantic google-genai python-dotenv
```

For the Gemini script, create a `.env` file (never commit it):

```
GEMINI_API_KEY=your_api_key_here
```

## Run

```bash
python pydantic_course.py
python pydantic_courseX.py
python pydantic_gemini.py
```
