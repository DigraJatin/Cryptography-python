from zxcvbn import zxcvbn
from getpass import getpass
import bcrypt

def check_password_strength(password):
    result = zxcvbn(password)
    score = result['score']  # Score is between 0 and 4
    feedback = result['feedback']
    Warnings = feedback.get('warning', '')
    Suggestions = feedback.get('suggestions', [])
    return {
        'score': score,
        'warnings': Warnings,
        'suggestions': Suggestions
    }
    
def hash_password(password):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed

def verify_password(pw_attemp, hashed):
    if bcrypt.checkpw(pw_attemp, hashed):
        return "Correct"
    return "Incorrect"

if __name__ == "__main__":
    pass1 = getpass("Enter a password to check its strength: ")
    print(check_password_strength("pass1"))
    saveHashPw = hash_password(pass1)
    print("Hashed Password:", saveHashPw)
    pw_attemp = getpass("Re-enter your password for verification: ").encode()
    print(verify_password(pw_attemp, saveHashPw))