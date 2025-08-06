import os
from datetime import datetime, timedelta
import random

# Create commits for both 2023 and 2024
years = [2023, 2024]
total_commits = 0

for year in years:
    start_date = datetime(year, 1, 1)
    
    # Number of days in the year (account for leap years)
    days_in_year = 366 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 365
    
    # Number of commits for this year (500 per year for 1000 total)
    commits_per_year = 500
    
    print(f"Creating {commits_per_year} commits for {year}...")
    
    # Spread commits evenly across the year
    for i in range(commits_per_year):
        # Calculate day offset within this specific year
        day_offset = (i * days_in_year) // commits_per_year
        commit_date = start_date + timedelta(days=day_offset)
        
        # Add some randomness to the time (between 9 AM and 6 PM)
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")

        with open("hello.txt", "a") as f:
            f.write(f"Commit {total_commits + i + 1} on {commit_date_str}\n")

        os.system("git add .")
        os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "Commit {total_commits + i + 1} - {year}"')
    
    total_commits += commits_per_year

print("Committing done. Now pushing to GitHub...")
os.system("git push origin main")
print("All commits pushed successfully!")
print(f"Total commits created: {total_commits}") 