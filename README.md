# Auth System with Email OTP Verification

A secure Python-based authentication system with **sign-up and login** functionality that uses email-based **OTP verification**, strong password enforcement, and MongoDB for user data storage.  

This system is designed to be secure, simple, and easy to use for personal or small-scale projects.  

---

## Features

- **Sign Up**
  - Username and email validation  
  - Strong password enforcement (minimum 8 characters, including uppercase, lowercase, number, and special character)  
  - Email OTP verification (3-minute expiration)  

- **Log In**
  - Username and password authentication  
  - Email OTP verification for added security  

- **Security**
  - Passwords and OTPs are hashed using **bcrypt**  
  - OTPs expire after 3 minutes  
  - Prevents duplicate usernames and emails  

- **Email Validation**
  - Ensures the email format is valid and deliverable using `email-validator`  

- **MongoDB Integration**
  - User data is stored securely in a MongoDB collection  

---

## Prerequisites

- Python 3.10+  
- MongoDB (local or Atlas cloud instance)  
- Gmail account for sending OTPs (or another SMTP server)  

---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/karimmarwanw/2FA.git
cd 2FA
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Create a `.env` file**

```env
MONGO_URL=your_mongodb_connection_string
DB_NAME=your_database_name
COLLECTION_NAME=users
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_email_app_password
```

> **Note:** For Gmail, generate an [App Password](https://support.google.com/accounts/answer/185833?hl=en) instead of using your main password.  

4. **Run the application**

```bash
python main.py
```

---

## Usage

1. Run the program using `python main.py`.  
2. Choose **Sign Up** to create a new account.  
3. Enter your username, email, and password (must meet the security criteria).  
4. Receive an OTP via email and enter it to complete registration.  
5. Use **Log In** to authenticate using your username and password, followed by OTP verification.  

---

## Folder Structure

```
auth-system-otp/
│
├─ main.py               # Main authentication script
├─ user.py               # MongoDB user operations
├─ requirements.txt      # Python dependencies
└─ .env                  # Environment variables (not committed to git)
```

---

## Dependencies

- bcrypt  
- python-dotenv  
- pymongo  
- email-validator  

Install them all using:

```bash
pip install bcrypt python-dotenv pymongo email-validator
```

---

## Security Notes

- OTP codes expire in 3 minutes to prevent misuse.  
- Passwords and OTPs are hashed with `bcrypt` for secure storage.  
- Email validation ensures that invalid emails are rejected.  
- Duplicate usernames and emails are not allowed.  

---

## License

This project is licensed under the MIT License.