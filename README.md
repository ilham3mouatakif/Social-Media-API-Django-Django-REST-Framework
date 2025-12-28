# Social Media API

A robust Social Media Backend API built with Django and Django REST Framework.

## Features

- **User Management**: Authentication (JWT), Profiles, Registration.
- **Social Graph**: Follow/Unfollow users, Followers/Following lists.
- **Content**: Create, Read, Update, Delete Posts with media support.
- **Feed**: Personalized feed showing posts from followed users.
- **Interactions**: Like/Unlike posts, Comment on posts.
- **API Documentation**: Detailed endpoints for all actions.

## Tech Stack

- **Framework**: Django 5.x, Django REST Framework
- **Authentication**: SimpleJWT
- **Database**: SQLite (local), production-ready for PostgreSQL
- **Language**: Python 3.x

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository_url>
   cd social_project
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

4. **Run Server**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Authentication
- `POST /api/token/` - Obtain Access & Refresh Token
- `POST /api/token/refresh/` - Refresh Access Token
- `POST /api/register/` - Register new user

### Users
- `GET /api/users/` - List users
- `GET /api/users/{id}/` - Retrieve user profile
- `POST /api/users/{id}/follow/` - Follow user
- `POST /api/users/{id}/unfollow/` - Unfollow user
- `GET /api/users/{id}/followers/` - List followers
- `GET /api/users/{id}/following/` - List following

### Posts
- `GET /api/posts/` - List all posts
- `POST /api/posts/` - Create post
- `GET /api/posts/{id}/` - Retrieve post
- `PUT /api/posts/{id}/` - Update post (Coordinator only)
- `DELETE /api/posts/{id}/` - Delete post
- `POST /api/posts/{id}/like/` - Like post
- `POST /api/posts/{id}/unlike/` - Unlike post
- `GET /api/posts/{id}/comments/` - List comments
- `POST /api/posts/{id}/comments/` - Add comment

### Feed
- `GET /api/feed/` - User's personalized feed

## Testing

Run the test suite:
```bash
python manage.py test posts
```
