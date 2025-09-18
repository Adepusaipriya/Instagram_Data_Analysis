import pandas as pd
import json
import os

# Folder where your Instagram data is stored (inside 'media' folder)
import os

folder_path = r"C:\Users\saipr\OneDrive\Desktop\instagram data analysis\media\other"
print(os.listdir(folder_path))

# Find the first JSON file in the folder
json_file = r"C:\Users\saipr\OneDrive\Desktop\instagram data analysis\your_posts_1.json"

if not json_files:
    raise FileNotFoundError("No JSON file found in the media folder!")

json_file = os.path.join(folder_path, json_files[0])
print("Using JSON file:", json_file)

# Load JSON data
with open(json_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# Convert JSON to DataFrame
# Instagram JSON structure: posts are usually under 'media' or top-level list
try:
    df = pd.json_normalize(data, record_path=['media'])
except KeyError:
    # If 'media' key does not exist, try top-level
    df = pd.json_normalize(data)

# Save CSV
csv_file = os.path.join(folder_path, "instagram_posts.csv")
df.to_csv(csv_file, index=False)
print("CSV file created:", csv_file)
