import os
import bcrypt
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage
from user import create_user, find_user_by_username, find_user_by_email
import random
import re
from datetime import datetime, timedelta, timezone
from email_validator import validate_email, EmailNotValidError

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


def is_valid_email(email):
    try:
        email_info = validate_email(email, check_deliverability=True)
        return email_info.normalized
    except EmailNotValidError as e:
        print(f"Invalid email: {str(e)}")
        return None


def generate_otp():
    return f"{random.randint(100000, 999999)}"


def hash_otp(otp):
    return bcrypt.hashpw(otp.encode(), bcrypt.gensalt()).decode()


def verify_otp(plain_otp, hashed_otp, expires_at):
    if datetime.now(timezone.utc) > expires_at:
        return False, "expired"

    if not bcrypt.checkpw(plain_otp.encode(), hashed_otp.encode()):
        return False, "invalid"

    return True, "ok"


def send_otp_email(to_email, otp):
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")

    msg = EmailMessage()
    msg['Subject'] = "Your OTP Code"
    msg['From'] = sender_email
    msg['To'] = to_email
    msg.set_content(f"Your OTP code is: {otp}\n\nThis code expires in 3 minutes.")

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

    print(f"OTP sent to {to_email}")


def signup():
    print("\n" + "=" * 40)
    print("           Sign Up")
    print("=" * 40)

    while True:
        username = input('Enter your username: ')
        if not find_user_by_username(username):
            break
        print("Username already exists, please try again\n")

    while True:
        email_input = input('Enter your email: ')
        validated_email = is_valid_email(email_input)

        if validated_email:
            if not find_user_by_email(validated_email):
                email = validated_email
                break
            else:
                print("Email already exists, please try again\n")
        else:
            print("Please enter a valid email address.\n")

    while True:
        password = input('Enter your password: ')
        if is_strong_password(password):
            break
        print("Password must be at least 8 characters long and include upper, lower, digit, and special char.")

    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    otp = generate_otp()
    otp_hash = hash_otp(otp)
    otp_expires_at = datetime.now(timezone.utc) + timedelta(minutes=3)

    send_otp_email(email, otp)

    otp_attempts = 3
    while otp_attempts > 0:
        check_otp = input('Enter the OTP sent to your email: ')
        valid, reason = verify_otp(check_otp, otp_hash, otp_expires_at)

        if valid:
            create_user(username, hashed_password, email)
            print("Account created successfully\n")
            return

        if reason == "expired":
            print("OTP expired. Signup failed.\n")
            return

        otp_attempts -= 1
        if otp_attempts > 0:
            print(f"Wrong OTP. {otp_attempts} attempts left.")
        else:
            print("Wrong OTP. Signup failed.\n")


def login():
    print("\n" + "=" * 40)
    print("            Log In")
    print("=" * 40)

    username = input('Enter your username: ')

    password_attempts = 3
    while password_attempts > 0:
        password = input('Enter your password: ')

        user = find_user_by_username(username)

        if not user:
            password_attempts -= 1
            if password_attempts > 0:
                print(f"Invalid credentials. {password_attempts} attempts left.")
            else:
                print("Invalid credentials. Login failed.\n")
            continue

        if bcrypt.checkpw(password.encode(), user['password'].encode()):
            otp = generate_otp()
            otp_hash = hash_otp(otp)
            otp_expires_at = datetime.now(timezone.utc) + timedelta(minutes=3)

            send_otp_email(user['email'], otp)

            otp_attempts = 3
            while otp_attempts > 0:
                check_otp = input('Enter the OTP sent to your email: ')
                valid, reason = verify_otp(check_otp, otp_hash, otp_expires_at)

                if valid:
                    print("Login successful\n")
                    return

                if reason == "expired":
                    print("OTP expired. Login failed.\n")
                    return

                otp_attempts -= 1
                if otp_attempts > 0:
                    print(f"Wrong OTP. {otp_attempts} attempts left.")
                else:
                    print("Wrong OTP. Login failed.\n")
            return

        password_attempts -= 1
        if password_attempts > 0:
            print(f"Invalid credentials. {password_attempts} attempts left.")
        else:
            print("Invalid credentials. Login failed.\n")


def main():
    while True:
        print("\n" + "=" * 40)
        print("         Welcome to Auth System")
        print("=" * 40)
        print("1. Sign Up")
        print("2. Log In")
        print("3. Exit")
        print("=" * 40)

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