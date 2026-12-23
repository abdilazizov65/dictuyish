matn = input("soz kiriting :")
matndict=dict()
for i in matn :
    if i not in matndict:
        matndict[i]=1
    else :
        matndict[i]+=1

print(matndict)