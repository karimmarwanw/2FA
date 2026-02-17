import os
import bcrypt
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage
from user import create_user, find_user_by_username
import random
import re

load_dotenv()


def is_strong_password(password):
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'[0-9]', password):
        return False
    if not re.search(r'[^A-Za-z0-9]', password):
        return False
    return True

def signup():
    print("\n" + "="*40)
    print("           Sign Up")
    print("="*40)
    username = input('Enter your username: ')
    while True:
        password = input('Enter your password: ')
        if is_strong_password(password):
            break
        else:
            print("Password must be at least 8 characters long, contain at least one uppercase letter, one lowercase letter, one digit, and one special character. Please try again.")
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    hashed_password_str = hashed_password.decode('utf-8')
    email = input('Enter your email: ')

    otp = f"{random.randint(100000, 999999)}"

    send_otp_email(email, otp)
    otp_attempts = 3
    while otp_attempts > 0:
        check_otp = input('Enter the OTP sent to your email: ')
        if check_otp == otp:
            create_user(username, hashed_password_str, email)
            print("Account created successfully\n")
            return
        else:
            otp_attempts -= 1
            if otp_attempts > 0:
                print(f"Wrong OTP. You have {otp_attempts} attempts left.")
            else:
                print("Wrong OTP. No attempts left. Signup failed.\n")

def login():
    print("\n" + "="*40)
    print("            Log In")
    print("="*40)
    username = input('Enter your username: ')
    user = find_user_by_username(username)
    if user:
        password_attempts = 3
        while password_attempts > 0:
            password = input('Enter your password: ')
            if bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
                otp = f"{random.randint(100000, 999999)}"
                send_otp_email(user['email'], otp)
                otp_attempts = 3
                while otp_attempts > 0:
                    check_otp = input('Enter the OTP sent to your email: ')
                    if check_otp == otp:
                        print("Login successful\n")
                        return
                    else:
                        otp_attempts -= 1
                        if otp_attempts > 0:
                            print(f"Wrong OTP. You have {otp_attempts} attempts left.")
                        else:
                            print("Wrong OTP. No attempts left. Login failed.\n")
                return
            else:
                password_attempts -= 1
                if password_attempts > 0:
                    print(f"Invalid credentials. You have {password_attempts} attempts left.")
                else:
                    print("Invalid credentials. No attempts left. Login failed.\n")
    else:
        print("Username not found\n")

def send_otp_email(to_email, otp):
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")

    msg = EmailMessage()
    msg['Subject'] = "Your OTP Code"
    msg['From'] = sender_email
    msg['To'] = to_email
    msg.set_content(f"Your OTP code is: {otp}")

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

    print(f"OTP sent to {to_email}")

def main():
    while True:
        print("\n" + "="*40)
        print("         Welcome to Auth System")
        print("="*40)
        print("1. Sign Up")
        print("2. Log In")
        print("3. Exit")
        print("="*40)
        choice = input("Choose an option: ")

        if choice == '1':
            signup()
        elif choice == '2':
            login()
        elif choice == '3':
            print("\nThank you for using the Auth System. Goodbye!\n")
            break
        else:
            print("Invalid option, please try again.\n")

if __name__ == "__main__":
    main()
