def main():
    faces = input("==> ")
    print(convert(faces))

def convert(faces):
    if ":)" and ":(" in faces:
        return(faces.replace(":)", "🙂").replace(":(", "🙁"))
    elif ":)" in faces:
        return(faces.replace(":)", "🙂"))
    elif ":(" in faces:
        return(faces.replace(":(", "🙁"))
    else:
        return(faces)

main()








