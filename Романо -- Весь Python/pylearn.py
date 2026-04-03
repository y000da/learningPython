import jwt

data = {"payload": "data", "id": 12345678}
algs = ["HS256", "HS512"]

token = jwt.encode(data, "secret-keysecret-keysecret-keysecret-key")
data_out = jwt.decode(token, "secret-keysecret-keysecret-keysecret-key", algorithms=algs)
print(token)
print(data_out)
