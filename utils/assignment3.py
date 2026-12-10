import glob#find paths that match a pattern
import os #craete folders and join parts of a path.
import shutil# load python's tools for copying files
input_folder ="part3_input"#this folder will hold the original files
output_folder="part3_output"#this folder will hold the copies
os.makedirs(input_folder,exist_ok=True)#create the input folder if needed
os.makedirs(output_folder,exist_ok=True)#create the output folder if needed
patterns= os.path.join(input_folder,"*.txt")#Build a search pattern for .txt names.
matches=glob.glob(patterns)#Get a list of matching paths
for path in sorted(matches): #Go through the matches in alphabtical order
    shutil.copy2(path, output_folder)#Copy the file into the output folder
    print(f"Copied:{path}")#show which file was copied.

