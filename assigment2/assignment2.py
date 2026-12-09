import yaml #load the YAML library
with open("assignment2_config.yaml","r", encoding="utf-8")as file: #open the camera settings.
    settings=yaml.safe_load(file)#convert the YAML into Python dictionaries and lists.
side_folder=settings["cameras"]["side"]["folder"]#Go from cameras to side to folder
print(f"side folder:{side_folder}")#Display the value you founds
