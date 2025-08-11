def main():

    extensions = {'.gif' : "image/gif" ,'.jpg' : "image/jpeg" ,'.jpeg' : "image/jpeg" ,
'.png' : "image/png",'.pdf' : "application/pdf",'.txt' : "text/plain",'.zip' : "application/zip", '.bin' : "application/octet-stream" }

    name = ext_to_search(input("==> : "))

    if name in extensions:
        print(extensions[name])

def ext_to_search(name):
    if "." in name:
        name = name.strip().lower().split(".", 1)
        name = ("." + name[1])
        name = name.strip().lower().split(".", -1)
        name = ("." + name[-1])
        return name

    else:
        print("application/octet-stream")

main()