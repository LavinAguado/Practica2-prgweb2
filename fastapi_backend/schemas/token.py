from pydantic import BaseModel
from schemas.user import UserAuthResponse

class Token(BaseModel):
    token: str
    user: UserAuthResponse

class TokenData(BaseModel):
    id: str | None = None
