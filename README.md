# 🔐 Vault: Cryptographic Key & Passphrase Generator

A full-stack, locally-hosted security utility designed to generate cryptographically secure passwords and passphrases. 

Unlike standard generators that rely on arbitrary complexity rules, Vault mathematically calculates the **Shannon Entropy** of the generated key, estimates offline brute-force vulnerability, and queries live threat intelligence databases using **k-Anonymity** to ensure the key hasn't been compromised in known data breaches.

![Vault UI Preview](https://via.placeholder.com/800x400.png?text=Vault+Generator+UI) *(Note: Replace this link with a screenshot of your app once uploaded!)*

## 🚀 Key Features

* **Cryptographically Secure:** Utilizes Python's `secrets` module (tapping into OS-level randomness) rather than the predictable `random` module.
* **Shannon Entropy Calculation:** Dynamically grades password strength in bits ($E = L \times \log_2(R)$) based on the specific character pools selected by the user.
* **Brute-Force Estimation:** Translates entropy into a real-world "Time-to-Crack" metric against a theoretical 10-billion-guess/second offline GPU cluster.
* **Threat Intel Integration (Have I Been Pwned):** Checks keys against known breaches. It employs **k-Anonymity** by hashing the password locally (SHA-1) and sending only the first 5 characters of the hash to the API, ensuring the generated password is never exposed over the network.
* **Passphrase Methodology:** Supports the generation of multi-word passphrases, aligning with modern NIST guidelines for memorable, high-entropy security keys.
* **Glassmorphism UI:** A sleek, dark-mode front-end built with vanilla HTML/CSS and subtle SVG background animations.

## 🛠️ Tech Stack
* **Backend:** Python 3, Flask, `hashlib`, `requests`
* **Frontend:** HTML5, CSS3, Vanilla JavaScript
* **External API:** Have I Been Pwned (HIBP) V3 API

## ⚙️ Installation & Usage

1. Clone the repository:
   ```bash
   git clone [https://github.com/TadirNeni/Secure-Vault-Generator.git](https://github.com/TadirNeni/Secure-Vault-Generator.git)

2.  Navigate to the directory:

Bash
cd Secure-Vault-Generator

3. Install the required dependencies:

Bash
pip install Flask requests

4. Run the local server:

Bash
python app.py

5. Open your web browser and navigate to http://127.0.0.1:5000.


🛡️ Security Note
This tool is built for educational demonstration and local use. Because the Flask server runs locally, your generated passwords remain on your machine (aside from the secure 5-character hash prefix sent to HIBP).