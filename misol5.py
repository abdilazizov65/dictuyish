royhat = {"aziz":0,"vali":0,"aziza":0,"jasur":0}
n = int (input("nechta ovoz olamiz :"))
for i in range(n) :
    ovoz = input ("aziz \n vali \n aziza \n jasur \n qay biriga ovoz beramiz")
    royhat[ovoz]+=1
    
  
max="aziz"
print(royhat)
for i in royhat:
    if royhat[i]>royhat[max]:
        max=i

print(f"golib {max}")