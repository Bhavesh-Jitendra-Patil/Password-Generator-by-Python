def password_Genrator():
    import string
    import random

    print("__--__Welcome To Random Password Genrator__--__\n")

    if __name__ == "__main__":
        str1 = string.ascii_lowercase
        str2 = string.ascii_uppercase
        str3 = string.digits
        str4 = string.punctuation

        length = int(input("Enter Your Length Of Password : "))
        min_length = int(8)

        if length >= min_length:

            password = []

            password.extend(list(str1))
            password.extend(list(str2))
            password.extend(list(str3))
            password.extend(list(str4))

            random.shuffle(password)
        
            print("".join(password[0:length]))   # "".join = remove space and join letters of password from 0 to length of user

        else:
            print("Enter Minimun Length Eight(8).")

password_Genrator()
