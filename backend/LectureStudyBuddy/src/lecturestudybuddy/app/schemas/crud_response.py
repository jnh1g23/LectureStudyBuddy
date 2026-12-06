from pydantic import BaseModel

class CrudResponse(BaseModel):
    success: bool
    validationErrors: list[str] | None