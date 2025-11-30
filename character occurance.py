string=input("pls enter your own words: ")

char=input("pls enter your own character: ")
i=0
count=0

while(i < len(string)):
    if(string [i]==char):
        count=count+1

    i=i+1

print("the total number of times",char,"has occured=", count)
    