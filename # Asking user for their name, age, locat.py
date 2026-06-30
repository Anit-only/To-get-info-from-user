# Asking user for their name, age, location and employment status and then giving them a response based on their input.

#First asking for the name.

Name = input("Please enter your first and last name (if dont have  last name write none there) ").title().strip()

First, Last = Name.split(" ")

#Now asking for age

Age = input(("Fill your AGE "))

#Now adking for location

Location = input ("where you you live ").capitalize()

#asking if the person is employed or unemployed

job = input("Are you employed OR unemployed ")

if job == "employed":

    print(f"Welcome {First}, hope you are fine. As you filled your age {Age} \nWe are happy you have a job. We like to send you our mearch \n{Location} at your home. Thanks for \nvisting our website {First}")

else:
    
    print(f"Welcome {First}, hope you are fine. As you filled your age {Age} \nWe like to help you find job. Near your location {Location}. \nIf you are intrested contect us through phone no 7009539652 or visit our work place.\nThank you for your time")
    

