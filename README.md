# CodeToAGI — Episode 66: Hashing, Encryption & Password Security

**Never Store a Plaintext Password — bcrypt, secrets, and JWT**

## 🎯 What You’ll Learn

- Hashing with `hashlib` and why it's not enough for passwords
- Secure password hashing with `bcrypt` (slow + salted)
- Safe token generation with the `secrets` module
- JWT basics — signed, stateless identity tokens
- Building `AuthBot` — register, login, issue token, verify

---

## 📁 Project Structure

```bash
ep66-password-security/
├── authbot_challenge_solution.py     # Final Challenge Solution
├── authbot_live.py                   # Live Build from Video
├── requirements.txt
├── README.md
