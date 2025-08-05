import os
from config import GITHUB_TOKEN
from github_client import GitHubClient
from utils.logger import setup_logger
from reviewers.ai_reviewer import review_code_diff



OWNER, REPO = os.getenv("GITHUB_REPO").split("/")
TOKEN = os.getenv("GITHUB_TOKEN")

def main():

    client = GitHubClient(TOKEN)
    prs = client.get_open_pull_requests(OWNER, REPO)
    

    print(f"Found {len(prs)} open pull requests.")

    for pr in prs:
        pr_number = pr["number"]
        pr_title = pr["title"]
        print(f"Processing PR #{pr_number}: {pr_title}")

        # Fetch PR diffs
        diffs = client.get_pr_diffs(OWNER, REPO, pr_number)
        
        for filename, patch in diffs:
            print(f"File: {filename}")
            print(f"Patch:\n{patch}")

    print("AI REVIEWS")
    
    for filname,patch in diffs:
        
        print(f"\n--- {filename} ---" )
        print(patch)
        print("\nAI Review:")
        review =review_code_diff(filname, patch)
        print(review)
    
    
            
if __name__ == "__main__":
    main()