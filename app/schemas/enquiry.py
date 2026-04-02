from pydantic import BaseModel


class EnquiryCreate(BaseModel):
    message: str
