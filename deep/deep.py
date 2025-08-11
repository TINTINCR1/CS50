q = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ==> " )

a = str(q.strip().lower())

if a == "42" or a == "forty-two" or a == "forty two":
    print("Yes")
else:
    print("No")