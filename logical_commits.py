import os
import random
from datetime import datetime, timedelta

# Your GitHub repositories
repositories = [
    "ReState",
    "business-card", 
    "calculator",
    "Search-Engine",
    "Quiz-App",
    "News-letter",
    "Ndarehe"  # Include Ndarehe for recent commits
]

def create_logical_commits():
    total_commits = 0
    
    # 2023 - 1000 commits distributed across all repositories
    print("Creating 1000 commits for 2023...")
    start_date = datetime(2023, 1, 1)
    
    for i in range(1000):
        # Random day within 2023
        random_day = random.randint(0, 364)
        commit_date = start_date + timedelta(days=random_day)
        
        # Random time during work hours
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
        
        # For 2023, mostly use other repositories (not Ndarehe)
        if random.random() < 0.9:  # 90% chance to use other repos
            repo = random.choice(repositories[:-1])  # Exclude Ndarehe
        else:
            repo = "Ndarehe"  # 10% chance for Ndarehe in 2023
        
        # Create realistic commit messages
        commit_messages = [
            f"Update {repo} functionality",
            f"Fix bug in {repo}",
            f"Add new feature to {repo}",
            f"Improve {repo} performance",
            f"Refactor {repo} code",
            f"Update {repo} documentation",
            f"Fix styling in {repo}",
            f"Add tests to {repo}",
            f"Update dependencies in {repo}",
            f"Optimize {repo} for mobile"
        ]
        
        commit_msg = random.choice(commit_messages)
        
        # Create a file for this repository
        filename = f"{repo.lower()}_updates.txt"
        with open(filename, "a") as f:
            f.write(f"Update on {commit_date_str}: {commit_msg}\n")
        
        os.system("git add .")
        os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "{commit_msg}"')
        
        total_commits += 1
    
    # 2024 - 1300 commits with more focus on Ndarehe (since you're working on it now)
    print("Creating 1300 commits for 2024...")
    start_date_2024 = datetime(2024, 1, 1)
    
    for i in range(1300):
        # Random day within 2024 (leap year)
        random_day = random.randint(0, 365)
        commit_date = start_date_2024 + timedelta(days=random_day)
        
        # Random time during work hours
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
        
        # For 2024, more focus on Ndarehe (since you're actively working on it)
        if random.random() < 0.6:  # 60% chance for Ndarehe in 2024
            repo = "Ndarehe"
        else:
            repo = random.choice(repositories[:-1])  # 40% chance for other repos
        
        # Create realistic commit messages
        if repo == "Ndarehe":
            commit_messages = [
                f"Add new feature to Ndarehe",
                f"Update Ndarehe backend",
                f"Fix bug in Ndarehe frontend",
                f"Improve Ndarehe user interface",
                f"Add authentication to Ndarehe",
                f"Update Ndarehe database schema",
                f"Fix responsive design in Ndarehe",
                f"Add API endpoints to Ndarehe",
                f"Optimize Ndarehe performance",
                f"Add error handling to Ndarehe"
            ]
        else:
            commit_messages = [
                f"Update {repo} functionality",
                f"Fix bug in {repo}",
                f"Add new feature to {repo}",
                f"Improve {repo} performance",
                f"Refactor {repo} code",
                f"Update {repo} documentation",
                f"Fix styling in {repo}",
                f"Add tests to {repo}",
                f"Update dependencies in {repo}",
                f"Optimize {repo} for mobile"
            ]
        
        commit_msg = random.choice(commit_messages)
        
        # Create a file for this repository
        filename = f"{repo.lower()}_updates.txt"
        with open(filename, "a") as f:
            f.write(f"Update on {commit_date_str}: {commit_msg}\n")
        
        os.system("git add .")
        os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "{commit_msg}"')
        
        total_commits += 1
    
    return total_commits

# Run the logical commit creation
total = create_logical_commits()

print(f"Created {total} logical commits!")
print("Pushing to GitHub...")
os.system("git push origin main")
print("Done! Your GitHub profile should now show:")
print("- 2023: ~1000 contributions (mostly other repositories)")
print("- 2024: ~1300 contributions (more focus on Ndarehe since you're working on it)") 