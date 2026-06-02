from fastapi import status

class BusinessException(Exception):
    def __init__(self, message: str, detail: str = None, status_code: int = status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.detail = detail
        self.status_code = status_code

class NotFoundException(BusinessException):
    def __init__(self, message: str = "Item no encontrado", detail: str = None):
        super().__init__(message=message, detail=detail, status_code=status.HTTP_404_NOT_FOUND)

class BadRequestException(BusinessException):
    def __init__(self, message: str = "Petición inválida", detail: str = None):
        super().__init__(message=message, detail=detail, status_code=status.HTTP_400_BAD_REQUEST)

class UnauthorizedException(BusinessException):
    def __init__(self, message: str = "No autorizado", detail: str = None):
        super().__init__(message=message, detail=detail, status_code=status.HTTP_401_UNAUTHORIZED)

class ForbiddenException(BusinessException):
    def __init__(self, message: str = "Prohibido", detail: str = None):
        super().__init__(message=message, detail=detail, status_code=status.HTTP_403_FORBIDDEN)

class ConflictException(BusinessException):
    def __init__(self, message: str = "Conflicto", detail: str = None):
        super().__init__(message=message, detail=detail, status_code=status.HTTP_409_CONFLICT)
