program_name= "Assignment 1"# Store the name
with open("log.txt","w", encoding="utf-8") as file:# Open the log file for writing and close it automaticaly
    file.write(f"{program_name}started.\n")#Insert the program name and write the start message.
with open("log.txt","a", encoding="utf-8")as file:# Reopen the log in append mode to keep the fisrt line
    file.write(f"{program_name}finished.\n")#Add the finish message on the next line.
with open("log.txt","r", encoding="utf-8")as file:#Reopen the log in read mode.)
    log_contents= file.read()# Read the whole file and store its text in log_contents.
print(log_contents, end="")#show the text in the terminal using the newlines already in the file
