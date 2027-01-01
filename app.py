work={'new account':['aadhar','pen','pan-card','photo'],'kyc update':['aadhar','pan-card','photo','pen'],'mobile number change':['passbook', 'aadhar', 'new sim', 'pen']}
choice=input('Which work do you have?').lower()
if choice in work:
    things=work[choice]
    for i in things:
     print(i)
else:
   print("Sorry, I don't know this work yet")