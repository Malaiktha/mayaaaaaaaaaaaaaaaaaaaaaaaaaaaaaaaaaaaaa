first_name=input('enter your first_name: ')
last_name=input('enter your last_name: ')
email=input('enter your email: ')
re_email=input('re enter your email: ')
password = input("enter your password: ") 

if not (firsT_name and last_name and email and re_email and password):
    print('all fields are mandatory')
elif not (first_name.isalpha() and last_name.isalpha()): 

    print('please enter letters only')
if not first_name:
    print('first name cannot be empty')
elif first_name.isalpha():
    print('please enter letters only')
else:
    print('valid')
last_name=input('enter your last_name: ')
if not last_name:
    print('last name cannot be empty')
elif last_name.isalpha():
    print('please enter letters only')
else:
    print('valid')
email=input('enter your email: ')
if not email:
     print('email cannot be empty') 
elif '@' not in email or '.' not in email:
    print("invalid email address: ")
else:
    print("valid email address: ")


re_email=input('re enter your email: ')
if not re_email:
    print('re email cannot be empty')
elif re_email == email:
     print("Emails match: ")
else: ("Emails do not match:")
password = input("enter your password: ")