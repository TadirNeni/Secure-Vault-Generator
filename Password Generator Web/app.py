from flask import Flask, render_template, request
import secrets
import string
import math
import hashlib
import requests

app = Flask(__name__)

WORD_LIST = [
    "apple", "battery", "correct", "staple", "horse", "ocean", "guitar",
    "mountain", "router", "firewall", "encryption", "cipher", "protocol",
    "socket", "packet", "server", "proxy", "token", "hash", "cloud",
    "matrix", "quantum", "kernel", "malware", "sandbox", "phishing"
]

def evaluate_strength(entropy):
    if entropy < 40: return "Weak (Vulnerable to brute force)"
    elif entropy < 60: return "Moderate"
    elif entropy < 80: return "Strong"
    else: return "Very Strong (Highly resistant)"

def calculate_crack_time(entropy):
    """Estimates time to crack using an offline GPU cluster (10 billion guesses/sec)."""
    if entropy == 0: return "Instant"
    
    guesses_per_second = 10_000_000_000
    total_guesses = 2 ** entropy
    seconds = total_guesses / guesses_per_second
    
    if seconds < 1: return "Less than a second"
    elif seconds < 60: return f"{round(seconds)} seconds"
    elif seconds < 3600: return f"{round(seconds / 60)} minutes"
    elif seconds < 86400: return f"{round(seconds / 3600)} hours"
    elif seconds < 31536000: return f"{round(seconds / 86400)} days"
    else:
        years = seconds / 31536000
        if years > 1_000_000_000: return "Over a billion years"
        elif years > 1_000_000: return "Over a million years"
        return f"{round(years):,} years"

def check_pwned_password(password):
    """Checks HIBP API using k-Anonymity (sends only first 5 chars of SHA-1 hash)."""
    try:
        # 1. Hash the password using SHA-1
        sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
        
        # 2. Split the hash into a 5-character prefix and the rest (suffix)
        prefix = sha1_password[:5]
        suffix = sha1_password[5:]
        
        # 3. Send ONLY the 5-character prefix to the API
        url = f"https://api.pwnedpasswords.com/range/{prefix}"
        response = requests.get(url, timeout=5)
        
        if response.status_code != 200:
            return "API Error"
            
        # 4. Check the returned list of suffixes locally
        hashes = (line.split(':') for line in response.text.splitlines())
        for h, count in hashes:
            if h == suffix:
                return int(count) # Password has been breached
        return 0 # Password is safe
    except Exception:
        return "Network Error"

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    entropy = None
    strength = None
    crack_time = None
    pwned_count = None
    error = None

    if request.method == 'POST':
        gen_type = request.form.get('gen_type')
        
        if gen_type == 'password':
            length = int(request.form.get('length', 16))
            use_upper = request.form.get('upper') == 'on'
            use_lower = request.form.get('lower') == 'on'
            use_digits = request.form.get('digits') == 'on'
            use_symbols = request.form.get('symbols') == 'on'
            
            pool_size = 0
            characters = ''
            
            if use_upper: characters += string.ascii_uppercase; pool_size += 26
            if use_lower: characters += string.ascii_lowercase; pool_size += 26
            if use_digits: characters += string.digits; pool_size += 10
            if use_symbols: characters += string.punctuation; pool_size += len(string.punctuation)
                
            if not characters:
                error = "Error: You must select at least one character type."
            else:
                result = ''.join(secrets.choice(characters) for _ in range(length))
                entropy = round(length * math.log2(pool_size), 2)
                
        elif gen_type == 'passphrase':
            words = int(request.form.get('words', 4))
            result = '-'.join(secrets.choice(WORD_LIST) for _ in range(words))
            entropy = round(math.log2(len(WORD_LIST) ** words), 2)

        # If a result was successfully generated, calculate the new metrics
        if result:
            strength = evaluate_strength(entropy)
            crack_time = calculate_crack_time(entropy)
            pwned_count = check_pwned_password(result)

    return render_template('index.html', 
                           result=result, 
                           entropy=entropy, 
                           strength=strength, 
                           crack_time=crack_time,
                           pwned_count=pwned_count,
                           error=error)

if __name__ == '__main__':
    app.run(debug=True)