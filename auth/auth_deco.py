from functools import wraps
from fastapi import Request, HTTPException
from jose import jwt
import requests


JWKS_KEYS = None
JWKS_URL = "http://localhost:8180/realms/aminfotech/protocol/openid-connect/certs"


def get_jwts_keys(force_refresh=False):
    """Fetch JWKS Keys from okta, with optional force refresh"""
    global JWKS_KEYS
    if JWKS_KEYS is None or force_refresh:
        response = requests.get(JWKS_URL)
        response.raise_for_status()
        JWKS_KEYS = response.json()
    return JWKS_KEYS

def validate_token(token):
    """Validate the jwt token using okta public keys
    if the key is not found , refresh JWKS and try again. """
    try:
        unverified_header = jwt.get_unverified_header(token)
        jwks = get_jwts_keys()
        rsa_key = next(
            (key for key in jwks["keys"] if key["kid"] == unverified_header["kid"]), None
        )
        if not rsa_key:
            #try refreshing JWKS cache in case of key rotation
            jwks = get_jwts_keys(force_refresh=True)
            rsa_key = next(
                 (key for key in jwks["kid"] if key["kid"] == unverified_header["kid"]), None
            )
            if not rsa_key:
                raise Exception("RSA not found")
        payload = jwt.decode(
            token,
            rsa_key,
            algorithms=["RS256"],
            audience="account",
            issuer=JWKS_URL
        )
        return payload
    except Exception as e:
        print("ja holo na")
def require_jwt(func):
    """Decorator to enforce authentication on routes"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        request: Request = kwargs.get("request")
        token = kwargs.get("token")
        if not token:
            return 
        jwks = get_jwts_keys()
        print(jwks)
        if request is None:
            raise HTTPException(
                status_code=400,
                detail="Request object missing"
            )
        else:
            
            
            print(kwargs)
            payload = jwt.get_unverified_claims(token)
            print(payload)
            try:
                payload = validate_token(token)
                request.user=payload
                print(request.user)
            except Exception as e:
                print("holo na")
        return func(*args, **kwargs)
    return wrapper