from pydantic_settings import BaseSettings
from urllib.parse import quote_plus

class Settings(BaseSettings):
    db_username:str
    db_password:str
    db_name:str

    def db_url(self):
        encoded_password = quote_plus(self.db_password)
        db_url = f"mysql+mysqldb://{self.db_username}:{encoded_password}@localhost:3306/{self.db_name}"
        return db_url

    class Config:
        env_file = ".env"

settings = Settings()
