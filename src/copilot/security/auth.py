import jwt
class JWTVerifier:
 def __init__(self,jwks_url,audience,issuer):
  self.client=jwt.PyJWKClient(jwks_url);self.aud=audience;self.iss=issuer
 def verify(self,token):
  key=self.client.get_signing_key_from_jwt(token).key
  c=jwt.decode(token,key,algorithms=["RS256"],audience=self.aud,issuer=self.iss)
  return {"user_id":c["sub"],"tenant_id":c.get("tid") or c.get("tenant"),"roles":c.get("roles",[]),"claims":c}
