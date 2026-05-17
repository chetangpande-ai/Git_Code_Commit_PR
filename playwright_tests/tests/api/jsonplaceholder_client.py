"""
JSONPlaceholder API client for testing purposes.
Provides methods to interact with JSONPlaceholder API endpoints.
"""

from typing import List, Dict, Any, Optional
from tests.api.base_api_client import BaseAPIClient


class JSONPlaceholderAPI(BaseAPIClient):
    """API client for JSONPlaceholder (https://jsonplaceholder.typicode.com)."""
    
    def __init__(self, request_context):
        """Initialize JSONPlaceholder API client."""
        super().__init__(request_context, "https://jsonplaceholder.typicode.com")
    
    # Posts endpoints
    async def get_posts(self, user_id: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Get posts, optionally filtered by user ID.
        
        Args:
            user_id: Optional user ID to filter posts
            
        Returns:
            List of posts
        """
        if user_id:
            return await self.get(f"/posts?userId={user_id}")
        return await self.get("/posts")
    
    async def get_post(self, post_id: int) -> Dict[str, Any]:
        """
        Get a specific post by ID.
        
        Args:
            post_id: Post ID
            
        Returns:
            Post details
        """
        return await self.get(f"/posts/{post_id}")
    
    async def create_post(self, title: str, body: str, user_id: int) -> Dict[str, Any]:
        """
        Create a new post.
        
        Args:
            title: Post title
            body: Post body
            user_id: User ID
            
        Returns:
            Created post details
        """
        data = {"title": title, "body": body, "userId": user_id}
        return await self.post("/posts", json_data=data)
    
    async def update_post(self, post_id: int, title: str, body: str) -> Dict[str, Any]:
        """
        Update a post.
        
        Args:
            post_id: Post ID
            title: New title
            body: New body
            
        Returns:
            Updated post details
        """
        data = {"title": title, "body": body}
        return await self.put(f"/posts/{post_id}", json_data=data)
    
    async def delete_post(self, post_id: int) -> Dict[str, Any]:
        """
        Delete a post.
        
        Args:
            post_id: Post ID
            
        Returns:
            Response from delete
        """
        return await self.delete(f"/posts/{post_id}")
    
    # Comments endpoints
    async def get_comments(self, post_id: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Get comments, optionally filtered by post ID.
        
        Args:
            post_id: Optional post ID to filter comments
            
        Returns:
            List of comments
        """
        if post_id:
            return await self.get(f"/comments?postId={post_id}")
        return await self.get("/comments")
    
    async def get_comment(self, comment_id: int) -> Dict[str, Any]:
        """
        Get a specific comment by ID.
        
        Args:
            comment_id: Comment ID
            
        Returns:
            Comment details
        """
        return await self.get(f"/comments/{comment_id}")
    
    async def create_comment(
        self,
        post_id: int,
        name: str,
        email: str,
        body: str
    ) -> Dict[str, Any]:
        """
        Create a new comment.
        
        Args:
            post_id: Post ID
            name: Commenter name
            email: Commenter email
            body: Comment body
            
        Returns:
            Created comment details
        """
        data = {"postId": post_id, "name": name, "email": email, "body": body}
        return await self.post("/comments", json_data=data)
    
    # Users endpoints
    async def get_users(self) -> List[Dict[str, Any]]:
        """
        Get all users.
        
        Returns:
            List of users
        """
        return await self.get("/users")
    
    async def get_user(self, user_id: int) -> Dict[str, Any]:
        """
        Get a specific user by ID.
        
        Args:
            user_id: User ID
            
        Returns:
            User details
        """
        return await self.get(f"/users/{user_id}")
    
    async def create_user(self, name: str, email: str, username: str) -> Dict[str, Any]:
        """
        Create a new user.
        
        Args:
            name: User name
            email: User email
            username: Username
            
        Returns:
            Created user details
        """
        data = {"name": name, "email": email, "username": username}
        return await self.post("/users", json_data=data)
    
    # Todos endpoints
    async def get_todos(self, user_id: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Get todos, optionally filtered by user ID.
        
        Args:
            user_id: Optional user ID to filter todos
            
        Returns:
            List of todos
        """
        if user_id:
            return await self.get(f"/todos?userId={user_id}")
        return await self.get("/todos")
    
    async def get_todo(self, todo_id: int) -> Dict[str, Any]:
        """
        Get a specific todo by ID.
        
        Args:
            todo_id: Todo ID
            
        Returns:
            Todo details
        """
        return await self.get(f"/todos/{todo_id}")
