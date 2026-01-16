correctpwd="openAI123"
for i in range(1,4):
    enterpwd=input("Enter the password:")
    if(correctpwd==enterpwd):
        print("Login Successful")
        break
    elif(correctpwd!=enterpwd):
         if(i==4):
             print("Accout Locked")