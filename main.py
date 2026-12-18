inputstring=input("enter this string")

Vowels={}
vowels=['a','e','i','o','u' ]

for count in inputstring:
    if count in vowels:
        if count in Vowels:
            Vowels[count]+=1
        else:
            Vowels[count]=1


print(Vowels)