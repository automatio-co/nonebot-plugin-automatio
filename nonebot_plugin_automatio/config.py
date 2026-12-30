from pydantic import BaseModel


class Config(BaseModel):
    automatio_api_key: str = ""
    automatio_everyone: bool = False
    """Every call uses the key owner's credits, so only SUPERUSERS may call unless this is true."""
    automatio_max_chars: int = 1500
