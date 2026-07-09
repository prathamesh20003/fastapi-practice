from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class UserAccount(BaseModel):
    id: int
    username: str
    email: EmailStr
    password: str


class UserAbout(BaseModel):
    name: str
    age: int
    dob: datetime


class User(BaseModel):
    account: UserAccount
    details: UserAbout


m = User(
    account=UserAccount(id=1, username="a", email="a@gmail.com", password=""),
    details=UserAbout(name="amnsm msndm", age=30, dob=datetime.now()),
)
print(m.model_dump())
