from pydantic_settings import BaseSettings 

class Settings(BaseSettings):
    app_name: str = "studyscroll"
    database_url: str = "sqlite+aiosqlite:///./studyscroll.db"
    debug: bool = True

settings = Settings()



