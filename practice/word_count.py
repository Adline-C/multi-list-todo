sentence=input().lower().split()
dup={}
for word in sentence:
    if word in dup:
        dup[word]+=1
    else:
        dup[word]=1
for word in dup:
    if dup[word]>1:
        print(f"Repeated word: {word} Count: {dup[word]}")