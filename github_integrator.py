"""
GitHub integration module for committing code and creating pull requests.
"""

import os
import json
from pathlib import Path
from github import Github, GithubException
from git import Repo, GitCommandError
import logging

logger = logging.getLogger(__name__)


class GitHubIntegrator:
    """Handle GitHub operations: commits, PR creation, etc."""
    
    def __init__(self, token: str, repo_name: str, base_branch: str = "main"):
        """
        Initialize GitHub integrator.
        
        Args:
            token: GitHub API token
            repo_name: Repository in format 'owner/repo'
            base_branch: Base branch for PRs (default: main)
        """
        self.gh = Github(token)
        self.repo = self.gh.get_repo(repo_name)
        self.base_branch = base_branch
        self.repo_name = repo_name
        logger.info(f"Connected to GitHub repo: {repo_name}")
    
    def clone_repo(self, local_path: str) -> Repo:
        """Clone repository locally."""
        try:
            if Path(local_path).exists():
                logger.info(f"Using existing local repo at {local_path}")
                return Repo(local_path)
            
            clone_url = self.repo.clone_url
            logger.info(f"Cloning repo from {clone_url}")
            repo = Repo.clone_from(clone_url, local_path)
            return repo
        except GitCommandError as e:
            logger.error(f"Failed to clone repo: {e}")
            raise
    
    def commit_and_push(
        self, 
        local_path: str, 
        files: dict[str, str],
        branch_name: str,
        commit_message: str
    ) -> str:
        """
        Commit files and push to a new branch.
        
        Args:
            local_path: Path to local repository
            files: Dict of {file_path: content}
            branch_name: Name of branch to create and push to
            commit_message: Commit message
            
        Returns:
            Branch name
        """
        try:
            repo = Repo(local_path)
            
            # Create new branch from base
            base = repo.heads[self.base_branch]
            new_branch = repo.create_head(branch_name, base)
            new_branch.checkout()
            logger.info(f"Created and checked out branch: {branch_name}")
            
            # Write files
            for file_path, content in files.items():
                full_path = Path(local_path) / file_path
                full_path.parent.mkdir(parents=True, exist_ok=True)
                full_path.write_text(content)
                repo.index.add([file_path])
                logger.info(f"Added file: {file_path}")
            
            # Commit
            repo.index.commit(commit_message)
            logger.info(f"Committed: {commit_message}")
            
            # Push
            origin = repo.remote('origin')
            origin.push(branch_name)
            logger.info(f"Pushed branch: {branch_name}")
            
            return branch_name
        except GitCommandError as e:
            logger.error(f"Git operation failed: {e}")
            raise
    
    def create_pull_request(
        self,
        branch_name: str,
        title: str,
        description: str = ""
    ) -> str:
        """
        Create a pull request.
        
        Args:
            branch_name: Source branch name
            title: PR title
            description: PR description
            
        Returns:
            PR URL
        """
        try:
            pr = self.repo.create_pull(
                title=title,
                body=description,
                head=branch_name,
                base=self.base_branch
            )
            logger.info(f"Created PR: {pr.html_url}")
            return pr.html_url
        except GithubException as e:
            logger.error(f"Failed to create PR: {e}")
            raise
    
    def commit_and_create_pr(
        self,
        local_path: str,
        files: dict[str, str],
        branch_name: str,
        commit_message: str,
        pr_title: str,
        pr_description: str = ""
    ) -> dict:
        """
        Complete workflow: commit files and create PR.
        
        Args:
            local_path: Path to local repository
            files: Dict of {file_path: content}
            branch_name: Name of branch to create
            commit_message: Commit message
            pr_title: PR title
            pr_description: PR description
            
        Returns:
            Dict with branch_name and pr_url
        """
        self.commit_and_push(local_path, files, branch_name, commit_message)
        pr_url = self.create_pull_request(branch_name, pr_title, pr_description)
        
        return {
            "branch_name": branch_name,
            "pr_url": pr_url,
            "status": "success"
        }
