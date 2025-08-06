import os
from datetime import datetime, timedelta
import random

# Create commits for both 2023 and 2024
total_commits = 0

# First, create commits for 2023
print("Creating 500 commits for 2023...")
start_date_2023 = datetime(2023, 1, 1)
days_in_2023 = 365

for i in range(500):
    # Calculate day offset within 2023
    day_offset = (i * days_in_2023) // 500
    commit_date = start_date_2023 + timedelta(days=day_offset)
    
    # Add some randomness to the time (between 9 AM and 6 PM)
    hour = random.randint(9, 18)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
    commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")

    with open("hello.txt", "a") as f:
        f.write(f"Commit {total_commits + i + 1} on {commit_date_str}\n")

    os.system("git add .")
    os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "Commit {total_commits + i + 1} - 2023"')

total_commits += 500

# Now create commits for 2024
print("Creating 500 commits for 2024...")
start_date_2024 = datetime(2024, 1, 1)
days_in_2024 = 366  # 2024 is a leap year

for i in range(500):
    # Calculate day offset within 2024
    day_offset = (i * days_in_2024) // 500
    commit_date = start_date_2024 + timedelta(days=day_offset)
    
    # Add some randomness to the time (between 9 AM and 6 PM)
    hour = random.randint(9, 18)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
    commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")

    with open("hello.txt", "a") as f:
        f.write(f"Commit {total_commits + i + 1} on {commit_date_str}\n")

    os.system("git add .")
    os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "Commit {total_commits + i + 1} - 2024"')

total_commits += 500

print("Committing done. Now pushing to GitHub...")
os.system("git push origin main")
print("All commits pushed successfully!")
print(f"Total commits created: {total_commits}") 