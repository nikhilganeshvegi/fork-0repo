import argon2
password = "nikhil@4321"
ph = argon2.PasswordHasher()
hash_pass = ph.hash(password)
print(hash_pass)