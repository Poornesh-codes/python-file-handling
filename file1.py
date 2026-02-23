try:
    with open ("sample.txt","r") as fp:
        print("reading the file data:")
        lines=fp.readlines()
        print("line 1",lines[0].strip("\n"))
        print("line 2",lines[1].strip("\n"))
except:
    print(f"Error: the file sample.txt was not found")