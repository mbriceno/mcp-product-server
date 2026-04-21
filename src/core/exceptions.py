import logging

from fastapi import HTTPException

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


async def handle_service_exception(exc: Exception):
    """
    Mapea excepciones de la capa de servicio a códigos de estado HTTP y registra logs.
    """
    if isinstance(exc, ValueError):
        logger.warning("Error de validación en el servicio: %s", exc)
        raise HTTPException(status_code=400, detail=str(exc))

    # Para errores inesperados (500), registramos el error con exc_info para ver el traceback
    logger.error("Error interno no controlado: %s", exc, exc_info=True)
    raise HTTPException(status_code=500, detail="Internal Server Error")
