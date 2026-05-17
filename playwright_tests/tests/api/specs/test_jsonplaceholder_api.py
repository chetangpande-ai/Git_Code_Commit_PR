"""
API tests for JSONPlaceholder service.
Tests for CRUD operations, response validation, and data integrity.
"""

import pytest
from tests.api.jsonplaceholder_client import JSONPlaceholderAPI


class TestJSONPlaceholderPosts:
    """Test suite for Posts API endpoints."""
    
    @pytest.mark.api
    @pytest.mark.smoke
    async def test_get_all_posts(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving all posts."""
        posts = await jsonplaceholder_api.get_posts()
        
        assert isinstance(posts, list), "Posts should be a list"
        assert len(posts) > 0, "Should have at least one post"
        assert len(posts) == 100, "JSONPlaceholder should have 100 posts"
    
    @pytest.mark.api
    @pytest.mark.smoke
    async def test_get_specific_post(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving a specific post by ID."""
        post = await jsonplaceholder_api.get_post(1)
        
        assert isinstance(post, dict), "Post should be a dictionary"
        assert "id" in post, "Post should have an ID"
        assert post["id"] == 1, "Post ID should match request"
        assert "title" in post, "Post should have a title"
        assert "body" in post, "Post should have a body"
        assert "userId" in post, "Post should have a userId"
    
    @pytest.mark.api
    @pytest.mark.regression
    async def test_get_posts_by_user(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving posts filtered by user ID."""
        user_id = 1
        posts = await jsonplaceholder_api.get_posts(user_id=user_id)
        
        assert isinstance(posts, list), "Posts should be a list"
        assert all(post["userId"] == user_id for post in posts), \
            f"All posts should belong to user {user_id}"
    
    @pytest.mark.api
    async def test_create_post(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test creating a new post."""
        post_data = {
            "title": "Test Post",
            "body": "This is a test post created by automation",
            "userId": 1
        }
        
        response = await jsonplaceholder_api.create_post(
            title=post_data["title"],
            body=post_data["body"],
            user_id=post_data["userId"]
        )
        
        assert "id" in response, "Response should have an ID"
        assert response["title"] == post_data["title"], "Title should match"
        assert response["body"] == post_data["body"], "Body should match"
        assert response["userId"] == post_data["userId"], "UserId should match"
    
    @pytest.mark.api
    async def test_update_post(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test updating a post."""
        post_id = 1
        new_title = "Updated Title"
        new_body = "Updated body content"
        
        response = await jsonplaceholder_api.update_post(
            post_id=post_id,
            title=new_title,
            body=new_body
        )
        
        assert response["id"] == post_id, "Post ID should remain unchanged"
        assert response["title"] == new_title, "Title should be updated"
        assert response["body"] == new_body, "Body should be updated"
    
    @pytest.mark.api
    async def test_delete_post(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test deleting a post."""
        post_id = 1
        
        response = await jsonplaceholder_api.delete_post(post_id)
        
        # JSONPlaceholder returns empty object for delete
        assert isinstance(response, dict), "Response should be a dictionary"
    
    @pytest.mark.api
    @pytest.mark.regression
    async def test_post_required_fields(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test that posts have required fields."""
        posts = await jsonplaceholder_api.get_posts()
        required_fields = ["id", "title", "body", "userId"]
        
        for post in posts[:5]:  # Check first 5 posts
            for field in required_fields:
                assert field in post, f"Post should have '{field}' field"


class TestJSONPlaceholderComments:
    """Test suite for Comments API endpoints."""
    
    @pytest.mark.api
    @pytest.mark.smoke
    async def test_get_all_comments(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving all comments."""
        comments = await jsonplaceholder_api.get_comments()
        
        assert isinstance(comments, list), "Comments should be a list"
        assert len(comments) > 0, "Should have at least one comment"
    
    @pytest.mark.api
    async def test_get_comments_by_post(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving comments for a specific post."""
        post_id = 1
        comments = await jsonplaceholder_api.get_comments(post_id=post_id)
        
        assert isinstance(comments, list), "Comments should be a list"
        assert all(c["postId"] == post_id for c in comments), \
            f"All comments should belong to post {post_id}"
    
    @pytest.mark.api
    async def test_get_specific_comment(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving a specific comment by ID."""
        comment = await jsonplaceholder_api.get_comment(1)
        
        assert isinstance(comment, dict), "Comment should be a dictionary"
        assert "id" in comment, "Comment should have an ID"
        assert comment["id"] == 1, "Comment ID should match"
    
    @pytest.mark.api
    async def test_create_comment(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test creating a new comment."""
        comment_data = {
            "postId": 1,
            "name": "Test Comment",
            "email": "test@example.com",
            "body": "This is a test comment"
        }
        
        response = await jsonplaceholder_api.create_comment(
            post_id=comment_data["postId"],
            name=comment_data["name"],
            email=comment_data["email"],
            body=comment_data["body"]
        )
        
        assert response["postId"] == comment_data["postId"]
        assert response["name"] == comment_data["name"]
        assert response["email"] == comment_data["email"]
        assert response["body"] == comment_data["body"]


class TestJSONPlaceholderUsers:
    """Test suite for Users API endpoints."""
    
    @pytest.mark.api
    @pytest.mark.smoke
    async def test_get_all_users(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving all users."""
        users = await jsonplaceholder_api.get_users()
        
        assert isinstance(users, list), "Users should be a list"
        assert len(users) == 10, "JSONPlaceholder should have 10 users"
    
    @pytest.mark.api
    async def test_get_specific_user(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving a specific user by ID."""
        user = await jsonplaceholder_api.get_user(1)
        
        assert isinstance(user, dict), "User should be a dictionary"
        assert user["id"] == 1, "User ID should match"
        assert "name" in user, "User should have a name"
        assert "email" in user, "User should have an email"
    
    @pytest.mark.api
    async def test_create_user(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test creating a new user."""
        user_data = {
            "name": "Test User",
            "email": "testuser@example.com",
            "username": "testuser"
        }
        
        response = await jsonplaceholder_api.create_user(
            name=user_data["name"],
            email=user_data["email"],
            username=user_data["username"]
        )
        
        assert "id" in response, "Response should have an ID"
        assert response["name"] == user_data["name"]
        assert response["email"] == user_data["email"]
        assert response["username"] == user_data["username"]
    
    @pytest.mark.api
    @pytest.mark.regression
    async def test_user_required_fields(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test that users have required fields."""
        users = await jsonplaceholder_api.get_users()
        required_fields = ["id", "name", "email", "username"]
        
        for user in users[:3]:  # Check first 3 users
            for field in required_fields:
                assert field in user, f"User should have '{field}' field"


class TestJSONPlaceholderTodos:
    """Test suite for Todos API endpoints."""
    
    @pytest.mark.api
    @pytest.mark.smoke
    async def test_get_all_todos(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving all todos."""
        todos = await jsonplaceholder_api.get_todos()
        
        assert isinstance(todos, list), "Todos should be a list"
        assert len(todos) > 0, "Should have at least one todo"
    
    @pytest.mark.api
    async def test_get_todos_by_user(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving todos for a specific user."""
        user_id = 1
        todos = await jsonplaceholder_api.get_todos(user_id=user_id)
        
        assert isinstance(todos, list), "Todos should be a list"
        assert all(t["userId"] == user_id for t in todos), \
            f"All todos should belong to user {user_id}"
    
    @pytest.mark.api
    async def test_get_specific_todo(self, jsonplaceholder_api: JSONPlaceholderAPI):
        """Test retrieving a specific todo by ID."""
        todo = await jsonplaceholder_api.get_todo(1)
        
        assert isinstance(todo, dict), "Todo should be a dictionary"
        assert todo["id"] == 1, "Todo ID should match"
        assert "title" in todo, "Todo should have a title"
        assert "completed" in todo, "Todo should have a completed status"
