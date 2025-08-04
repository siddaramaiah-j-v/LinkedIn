# Mini LinkedIn-like Community Platform

A full-stack social networking platform built with Django REST Framework (backend) and Vanilla (frontend).

## 🛠️ Tech Stack

### Backend
- **Django** - Web framework
- **Django REST Framework** - API development
- **PostgreSQL** - Database (SQLite for development)
- **Django CORS Headers** - Cross-origin requests
- **JWT Authentication** - User authentication

### Frontend
- **Vanilla Javascript**

## 📋 Features

### ✅ User Authentication
- User registration with email and password
- User login/logout
- JWT-based authentication
- Protected routes

### ✅ User Profile
- User profile with name, email, and bio
- Profile page displaying user information
- Edit profile functionality

### ✅ Post Management
- Create text-only posts
- View all posts in home feed
- Display author name and timestamp
- View user-specific posts on profile page

### ✅ Additional Features
- Responsive design
- Loading states
- Error handling
- Clean, modern UI

## 🏗️ Project Structure

```
mini_linkedin/
├── linkedin_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── linkedin_app/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
├── users/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
├── static/
│   └── index.html 
├── manage.py
└── requirements.txt
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+
- Git

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/siddaramaiah-j-v/LinkedIn.git
   cd linkedin
   ```

2. **Set up Python virtual environment**
   ```bash
   cd backend
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py loaddata intial_data.json
   ```
5. **set passwords**
   ```bash
   python manage.py shell
   from django.contrib.auth.models import User
   for user in User.objects.all():
      user.set_password('Test@123')  # set your desired password
      user.save()
   ```

5. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the Django development server**
   ```bash
   python manage.py runserver
   ```
   Backend will be available at `http://localhost:8000`

## 📱 Usage

### Demo Users
You can create your own users through the registration page, or use these demo credentials:

**Demo User 1:**
- Email: `jane.smith@email.com`
- Password: `demo123456`

**Demo User 2:**
- Email: `john.doe@email.com`
- Password: `Test@123`

**Admin User:**
- Email: `mike.johnson@email.com`
- Password: `admin123456`

## 🚀 Deployment

### Backend Deployment (Render)

**Deploy to Render**
   - Connect your GitHub repository
   - Set environment variables
   - Deploy automatically

   
## 🔧 API Endpoints

### Authentication:
- POST `/api/auth/register/` - User registration
- POST `/api/auth/login/` - User login  
- POST `/api/auth/logout/` - User logout
- GET `/api/auth/user/` - Get current user

### Users:
- GET `/api/users/` - List all users
- GET `/api/users/{id}/` - Get user details
- PATCH `/api/users/{id}/` - Update user profile

### Posts:
- GET `/api/posts/` - Get feed posts
- POST `/api/posts/` - Create new post
- GET `/api/posts/{id}/` - Get post details
- POST `/api/posts/{id}/like/` - Toggle like on post
- GET `/api/posts/{id}/comments/` - Get post comments
- POST `/api/posts/{id}/comments/` - Add comment

### Connections:
- POST `/api/connections/send/{user_id}/` - Send connection request
- POST `/api/connections/respond/{connection_id}/` - Accept/decline request
- GET `/api/connections/my/` - Get user's connections
- GET `/api/connections/requests/` - Get pending requests

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django and Django REST Framework documentation
- React documentation
- Tailwind CSS for styling
- The open-source community

## 📞 Contact

sidram - siddugowda1412@gmail.com

Project Link: [https://github.com/siddaramaiah-j-v/LinkedIn.git]