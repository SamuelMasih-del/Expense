
from datetime import date, datetime
from typing import Optional, Literal

from pydantic import BaseModel, Field, ConfigDict


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(max_length=255)
    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TransactionCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    amount: float = Field(gt=0, allow_inf_nan=False)
    transaction_type: Literal["income", "expense"]
    category: str = Field(min_length=1, max_length=100)
    payment_method: Optional[str] = Field(default=None, max_length=50)
    transaction_date: date = Field(default_factory=date.today)
    notes: Optional[str] = Field(default=None, max_length=500)


class TransactionUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    amount: Optional[float] = Field(default=None, gt=0, allow_inf_nan=False)
    transaction_type: Optional[Literal["income", "expense"]] = None
    category: Optional[str] = Field(default=None, min_length=1, max_length=100)
    payment_method: Optional[str] = Field(default=None, max_length=50)
    transaction_date: Optional[date] = None
    notes: Optional[str] = Field(default=None, max_length=500)


class TransactionResponse(BaseModel):
    id: int
    user_id: int
    title: str
    amount: float
    transaction_type: str
    category: str
    payment_method: Optional[str]
    transaction_date: date
    notes: Optional[str]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
