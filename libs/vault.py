import hvac

VAULT_URL = "http://127.0.0.1:8200"
ROLE_ID = "9b1682ac-a083-375f-a34b-1a0f2c82d652"
SECRET_ID = "fe4421b7-1616-c5bf-8589-cfb646448030"

def getsecrate():
    client = hvac.Client(url=VAULT_URL)
    login_response = client.auth.approle.login(
    role_id=ROLE_ID,
    secret_id=SECRET_ID
    )
    client.token = login_response['auth']['client_token']
    print(client.token)
    response = client.secrets.kv.v2.read_secret_version(
           path="fastapi",              # ONLY the leaf path
           mount_point="aminfotech"     # your engine name
    )
    print(response)
# Login using AppRole


# Set token


# Read secret (KV v2)


