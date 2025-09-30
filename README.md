# Gym Management System

A comprehensive gym management system built with Django that includes user management, payment processing, face recognition for attendance, and various gym-related features.

## Features

### 🏋️ Core Features
- **User Management**: Separate interfaces for Admin, Trainers, and Members
- **Face Recognition**: Automated attendance tracking using OpenCV
- **Payment Integration**: Multiple payment methods including Google Pay
- **Workout Management**: Video tutorials and workout plans
- **Diet Management**: Personalized diet charts and plans
- **Trainer Management**: Trainer profiles and scheduling
- **Product Management**: Gym equipment and supplement sales
- **Rewards System**: Member reward tracking
- **Feedback System**: User feedback collection

### 🔧 Technical Features
- **Django Framework**: Robust web framework with MVT architecture
- **MySQL Database**: Reliable data storage
- **Face Recognition**: OpenCV-based attendance system
- **Responsive Design**: Mobile-friendly interface
- **Secure Authentication**: User login and session management
- **File Upload**: Media and document handling

## Technology Stack

- **Backend**: Django 3.2.7, Python 3.6+
- **Database**: MySQL
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **ML/AI**: OpenCV, NumPy, Pickle
- **Payment**: Stripe, Google Pay
- **Other**: MySQL Connector

## Installation

### Prerequisites
- Python 3.6 or higher
- MySQL Server
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd gym
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Setup**
   - Create MySQL database named 'gym'
   - Update database credentials in `gym/settings.py`
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'gym',
           'HOST': 'localhost',
           'USER': 'your_username',
           'PASSWORD': 'your_password',
           'PORT': '3306',
       }
   }
   ```

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Open browser and go to `http://127.0.0.1:8000/`

