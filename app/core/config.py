from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

RAIZ = Path(__file__).resolve().parents[2]  # carpeta del proyecto (restaurante/)


class Configuracion(BaseSettings):
    NOMBRE_APP: str = "API Restaurante"
    PREFIJO_API: str = "/api/v1"
    RUTA_BD: str = "restaurante.db"  # relativa a la carpeta del proyecto

    model_config = SettingsConfigDict(env_file=RAIZ / ".env")


configuracion = Configuracion()
