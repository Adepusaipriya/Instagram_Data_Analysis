import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re
from collections import Counter

# -------------------------
# 1. Load Instagram JSON
# -------------------------
file_path = file_path = r"C:\Users\saipr\OneDrive\Desktop\instagram data analysis\posts\media.json"


with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

df = pd.json_normalize(data)

# -------------------------
# 2. Extract and clean data
# -------------------------
df = df[['caption.text', 'like_count', 'comment_count', 'taken_at']]
df.rename(columns={'caption.text': 'caption', 'taken_at': 'timestamp'}, inplace=True)
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s')

# Save CSV
df.to_csv(file_path = r"C:\Users\saipr\OneDrive\Desktop\instagram data analysis\posts\media.json")

# -------------------------
# 3. Basic analysis
# -------------------------
# Most liked posts
most_liked = df.sort_values('like_count', ascending=False).head(10)
print("Most liked posts:\n", most_liked)

# Most commented posts
most_commented = df.sort_values('comment_count', ascending=False).head(10)
print("Most commented posts:\n", most_commented)

# Posts per month
posts_per_month = df.groupby(df['timestamp'].dt.to_period('M')).size()

# -------------------------
# 4. Visualization
# -------------------------
sns.histplot(df['like_count'], bins=30, color='skyblue')
plt.title('Distribution of Likes')
plt.xlabel('Likes')
plt.ylabel('Number of Posts')
plt.show()

sns.histplot(df['comment_count'], bins=30, color='salmon')
plt.title('Distribution of Comments')
plt.xlabel('Comments')
plt.ylabel('Number of Posts')
plt.show()

posts_per_month.plot(kind='bar', figsize=(12,6), color='purple')
plt.title('Posts Per Month')
plt.xlabel('Month')
plt.ylabel('Number of Posts')
plt.show()

# -------------------------
# 5. Most used hashtags
# -------------------------
all_captions = ' '.join(df['caption'].dropna())
hashtags = re.findall(r'#\w+', all_captions)
top_hashtags = Counter(hashtags).most_common(20)
print("Top 20 hashtags:\n", top_hashtags)
