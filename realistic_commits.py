import os
import random
from datetime import datetime, timedelta

# Your GitHub repositories (excluding Ndarehe since it already has commits)
repositories = [
    "ReState",
    "business-card", 
    "calculator",
    "Search-Engine",
    "Quiz-App",
    "News-letter"
]

# Create a realistic commit pattern for 2023 and 2024
def create_realistic_commits():
    total_commits = 0
    
    # 2023 - More realistic pattern
    print("Creating realistic commits for 2023...")
    start_date = datetime(2023, 1, 1)
    
    # Create about 200-300 commits for 2023 (much more realistic)
    commits_2023 = random.randint(200, 300)
    
    for i in range(commits_2023):
        # Randomly skip some periods (weeks/months) to look realistic
        if random.random() < 0.3:  # 30% chance to skip a period
            continue
            
        # Random day within 2023
        random_day = random.randint(0, 364)
        commit_date = start_date + timedelta(days=random_day)
        
        # Random time during work hours
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
        
        # Random repository
        repo = random.choice(repositories)
        
        # Create different types of realistic commit messages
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
        
        # Add some randomness - sometimes multiple commits per day, sometimes none
        if random.random() < 0.2:  # 20% chance for another commit on same day
            continue
    
    # 2024 - Even more realistic with gaps
    print("Creating realistic commits for 2024...")
    start_date_2024 = datetime(2024, 1, 1)
    
    # Create about 150-250 commits for 2024
    commits_2024 = random.randint(150, 250)
    
    for i in range(commits_2024):
        # More gaps in 2024 to look realistic
        if random.random() < 0.4:  # 40% chance to skip
            continue
            
        # Random day within 2024 (leap year)
        random_day = random.randint(0, 365)
        commit_date = start_date_2024 + timedelta(days=random_day)
        
        # Random time during work hours
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        commit_date = commit_date.replace(hour=hour, minute=minute, second=second)
        commit_date_str = commit_date.strftime("%Y-%m-%d %H:%M:%S")
        
        # Random repository
        repo = random.choice(repositories)
        
        # Create different types of realistic commit messages
        commit_messages = [
            f"Enhance {repo} user experience",
            f"Fix responsive design in {repo}",
            f"Add new component to {repo}",
            f"Update {repo} API integration",
            f"Improve {repo} accessibility",
            f"Fix security issue in {repo}",
            f"Add error handling to {repo}",
            f"Update {repo} configuration",
            f"Optimize {repo} loading speed",
            f"Add validation to {repo} forms"
        ]
        
        commit_msg = random.choice(commit_messages)
        
        # Create a file for this repository
        filename = f"{repo.lower()}_updates.txt"
        with open(filename, "a") as f:
            f.write(f"Update on {commit_date_str}: {commit_msg}\n")
        
        os.system("git add .")
        os.system(f'git commit --date="{commit_date_str}" --author="Assia <tetaassia54@gmail.com>" -m "{commit_msg}"')
        
        total_commits += 1
        
        # Add some randomness
        if random.random() < 0.15:  # 15% chance for another commit on same day
            continue
    
    return total_commits

# Run the realistic commit creation
total = create_realistic_commits()

print(f"Created {total} realistic commits across all repositories!")
print("Pushing to GitHub...")
os.system("git push origin main")
print("Done! Your GitHub profile should now show a much more realistic activity pattern.") 