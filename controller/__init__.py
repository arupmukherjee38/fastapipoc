from fastapi import FastAPI, Header , Depends
import traceback
import socket
import schema.schema as s
import libs.vault as v
from auth.auth_deco import require_jwt
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

app = FastAPI(title="This is poc app")
#v.getsecrate();
security = HTTPBearer()

def get_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    return credentials.credentials
@app.get("/")
def home():
    try:
        return {
            "name": "api test",
            "host": socket.gethostname()
        }
    except Exception as ex:
        traceback.print_exc()
        return {'status': 'failed', 'error': str(ex)}

@app.post("/submitvote")
@require_jwt
def submit_vote(request: s.RequestSchema
                , auth: str = Header(None),token: str = Depends(get_token)):
    print(request.dict)
    print("HEADER =", auth)
    print("auth =", token)
    print("say_hello before:{}",say_hello.__name__)
    print("say_hello doc before:{}",say_hello.__doc__)
    # We "wrap" the function manually
    #decorated_hello = my_decorator(say_hello)
    say_hello()
    #decorated_hello()
    print("say_hello after:{}",say_hello.__name__)
    print("say_hello doc after:{}",say_hello.__doc__)
    return "vote done"


def my_decorator(original_function):
    def wrapper():
        print("--- Hello! I am the decorator. ---")
        original_function()
        print("--- Goodbye! Hope that was helpful. ---")
    return wrapper

@my_decorator
def say_hello():
    print("I am the core function: How are you?")

