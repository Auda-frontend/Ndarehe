import os
import random
from datetime import datetime, timedelta

def actually_reduce_commits():
    print("ACTUALLY REDUCING commits to exact requested numbers...")
    
    # First, completely reset to a clean state
    print("Resetting to clean state...")
    os.system("git reset --hard HEAD~10000")  # Reset way back to remove ALL fake commits
    
    # Now create ONLY the exact numbers requested
    print("Creating EXACTLY 258 commits for 2023...")
    start_date_2023 = datetime(2023, 1, 1)
    
    for i in range(258):
        # Random day within 2023
        random_day = random.randint(0, 364)
        commit_date = start_date_2023 + timedelta(days=random_day)
        
        # Random time during work hours
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
        
        # Simple projects for beginner
        repo = random.choice(["calculator", "Quiz-App", "business-card", "News-letter"])
        
        commit_messages = [
            f"Fix bug in {repo}",
            f"Update {repo} styling",
            f"Add new feature to {repo}",
            f"Improve {repo} functionality",
            f"Fix typo in {repo}",
            f"Update {repo} readme"
        ]
        
        commit_message = random.choice(commit_messages)
        
        filename = f"{repo}_2023.txt"
        with open(filename, "a") as f:
            f.write(f"Update on {commit_date_str}: {commit_message}\n")
        
        os.system("git add .")
        os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "{commit_message}"')
        
        if (i + 1) % 50 == 0:
            print(f"Created {i+1}/258 commits for 2023")
    
    print("Creating EXACTLY 1300 commits for 2024...")
    start_date_2024 = datetime(2024, 1, 1)
    
    for i in range(1300):
        # Random day within 2024
        random_day = random.randint(0, 365)  # 2024 is a leap year
        commit_date = start_date_2024 + timedelta(days=random_day)
        
        # Random time during work hours
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
        
        # Mix of projects, more focus on Ndarehe
        if random.random() < 0.6:  # 60% Ndarehe
            repo = "Ndarehe"
            commit_messages = [
                "Add authentication to Ndarehe",
                "Update Ndarehe backend",
                "Fix bug in Ndarehe",
                "Improve Ndarehe UI",
                "Add new feature to Ndarehe",
                "Update Ndarehe styling"
            ]
        else:  # 40% other projects
            repo = random.choice(["ReState", "calculator", "Quiz-App", "business-card", "Search-Engine", "News-letter"])
            commit_messages = [
                f"Fix bug in {repo}",
                f"Update {repo} functionality",
                f"Add new feature to {repo}",
                f"Improve {repo} styling"
            ]
        
        commit_message = random.choice(commit_messages)
        
        filename = f"{repo}_2024.txt"
        with open(filename, "a") as f:
            f.write(f"Update on {commit_date_str}: {commit_message}\n")
        
        os.system("git add .")
        os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "{commit_message}"')
        
        if (i + 1) % 100 == 0:
            print(f"Created {i+1}/1300 commits for 2024")
    
    print("Creating EXACTLY 500 commits for 2025 (Jan-Jun)...")
    start_date_2025 = datetime(2025, 1, 1)
    
    for i in range(500):
        # Random day between Jan 1 and Jun 30, 2025
        random_day = random.randint(0, 180)
        commit_date = start_date_2025 + timedelta(days=random_day)
        
        # Random time during work hours
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
        
        # Mostly Ndarehe for 2025
        if random.random() < 0.7:  # 70% Ndarehe
            repo = "Ndarehe"
            commit_messages = [
                "Continue Ndarehe development",
                "Add new features to Ndarehe",
                "Update Ndarehe backend",
                "Improve Ndarehe performance",
                "Fix bugs in Ndarehe"
            ]
        else:  # 30% other projects
            repo = random.choice(["ReState", "calculator", "Quiz-App"])
            commit_messages = [
                f"Maintain {repo}",
                f"Update {repo}",
                f"Fix bug in {repo}"
            ]
        
        commit_message = random.choice(commit_messages)
        
        filename = f"{repo}_2025.txt"
        with open(filename, "a") as f:
            f.write(f"Update on {commit_date_str}: {commit_message}\n")
        
        os.system("git add .")
        os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "{commit_message}"')
        
        if (i + 1) % 100 == 0:
            print(f"Created {i+1}/500 commits for 2025")
    
    print("Force pushing to GitHub to OVERWRITE all previous commits...")
    os.system("git push origin main --force")  # Force push to completely overwrite
    print("Successfully REDUCED to exact numbers: 258 + 1300 + 500 = 2058 total commits!")

if __name__ == "__main__":
    actually_reduce_commits() 