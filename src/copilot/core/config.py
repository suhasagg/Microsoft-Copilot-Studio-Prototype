from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
 model_config=SettingsConfigDict(env_file=".env",extra="ignore")
 profile:str="local";model_name:str="gpt-5-mini";database_url:str|None=None;redis_url:str|None=None
 jwks_url:str|None=None;jwt_audience:str|None=None;jwt_issuer:str|None=None
 graph_base_url:str="https://graph.microsoft.com/v1.0";graph_access_token:str|None=None
 dynamics_base_url:str|None=None;dynamics_access_token:str|None=None
 service_now_base_url:str|None=None;service_now_token:str|None=None
 request_timeout_s:float=20
 def validate_prod(self):
  if self.profile=="production":
   miss=[x for x in ("database_url","jwks_url","jwt_audience","jwt_issuer") if not getattr(self,x)]
   if miss:raise RuntimeError("missing production settings: "+",".join(miss))
  return self
