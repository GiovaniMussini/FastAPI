from typing import Optional, List
from pydantic import BaseModel, EmailStr

from schemas.artigo_schemas import ArtigoSchema

class UsuarioSchemasBase(BaseModel):
    id: Optional[int] = None
    nome: Optional[str] = None
    sobrenome: Optional[str] = None
    email: Optional[EmailStr] = None
    eh_admin: Optional[bool] = False
    
    class Config:
        from_attributes = True


class UsuarioSchemasCreate(UsuarioSchemasBase):
    senha: Optional[str]= None
    
class UsuarioSchemasArtigos(UsuarioSchemasBase):
    artigos: Optional[List[ArtigoSchema]] = None

class UsuarioSchemasUp(UsuarioSchemasBase):
    nome: Optional[str] = None
    sobrenome: Optional[str] = None
    email: Optional[EmailStr] = None
    senha: Optional[str] = None
    eh_admin: Optional[bool] = False