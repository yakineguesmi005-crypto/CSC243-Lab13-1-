rows=[]
sold={}
kinds={}
try:
    with open("snacks.txt") as file:
        for line in file:
            line=line.strip()
            if line=="":
                continue
            fields=line.split(",")
            name=fields[0]
            snack=fields[1]
            try:
                amount=int(fields[2])
            except ValueError:
                continue
            rows.append(name+","+snack+","+str(amount)+"\n")
            sold[name]=amount
            if snack not in kinds:
                kinds[snack]=[]
            kinds[snack].append(name)

    print(len(rows))
    print("Sold:",sold)
    print("Kinds:",kinds)
    print(len(kinds["chips"]))

    with open("big.txt","w") as file:
        for row in rows:
            fields=row.strip().split(",")
            if int(fields[2])>=3:
                file.write(fields[0]+"\n")
except FileNotFoundError:
    print("File not found.")
