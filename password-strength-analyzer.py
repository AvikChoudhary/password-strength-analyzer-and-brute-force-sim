import string
import random

def check_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    
    score = 0
    if length >= 8: score += 1
    if length >= 12: score += 1
    if has_upper: score += 1
    if has_lower: score += 1
    if has_digit: score += 1
    if has_special: score += 1
    
    if score >= 5: return "Strong", "Excellent - Very hard to crack"
    elif score >= 3: return "Medium", "Moderate - Use longer & more complex"
    else: return "Weak", "Poor - Change immediately"
    
def brute_force_estimate(password):
    charset_size = 0
    if any(c.islower() for c in password): charset_size += 26
    if any(c.isupper() for c in password): charset_size += 26
    if any(c.isdigit() for c in password): charset_size += 10
    if any(c in string.punctuation for c in password): charset_size += 32
    charset_size = max(charset_size, 26)
    
    attempts = charset_size ** len(password)
    seconds = attempts / 1_000_000_000
    return f"Estimated brute-force time: {seconds:.2f} seconds (on high-end hardware)"

def main():
    print("=== Password Strength Analyzer & Brute-Force Simulator ===\n")
    pwd = input("Enter a password to analyze: ")
    strength, feedback = check_strength(pwd)
    print(f"\nStrength: {strength}")
    print(feedback)
    print(brute_force_estimate(pwd))
    
    if strength != "Strong":
        print("\nSuggested strong password:")
        print(''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k=16)))

if __name__ == "__main__":
    main()
