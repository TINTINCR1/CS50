from validator_collection import validators

def main():
    e_mail_address = (input("What's your email address? "))
    try:
        Check_e_mail_address = validators.email(e_mail_address)
        print("Valid")
    except:
        print("Invalid")

if __name__ == "__main__":
    main()