from analyzer import analyze_password
from generator import generate_password
from hash_utils import hash_password


print("======================================")
print("   PASSWORD SECURITY ANALYZER")
print("======================================")
password = input("Enter your password: ")
print("Your password is:", password)
analyze_password(password)
print("\nSuggested Strong Password:")
print(generate_password(12))

print("\n----------- PASSWORD HASH -----------")
hashed_password = hash_password(password)
print(hashed_password)