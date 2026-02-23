with open("output.txt","a") as fp:
    user_input = input("Enter text to write in the file:")
    fp.write(user_input)
    user_input2 = input("Enter additional text to append in the file:")
    fp.write("\n" + user_input2)
with open("output.txt","r") as fp:
    print("final content of output.txt:")
    print(fp.read())