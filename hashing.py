import hashlib
"""
print(hashlib.algorithms_available)
print(hashlib.algorithms_guaranteed)

h = hashlib.new("SHA256")
h.update(b"Hello World!")

print(h.digest())
print(h.hexdigest())
"""
h = hashlib.new("SHA256")
password = "abcde12345"

h.update(password.encode())

password_hash = h.hexdigest()
print(password_hash)