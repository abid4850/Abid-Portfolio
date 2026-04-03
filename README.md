# Abid Portfolio

A Django-based personal portfolio website featuring dynamic content management, AI-powered blog generation, and automated image processing capabilities.

## Features

- **Dynamic Portfolio Management**: Organize and showcase projects, skills, education, and experience
- **Blog System**: Create, manage, and display blog posts with image attachments
- **AI-Powered Content**: Generate blog posts using AI integration
- **Automated Image Generation**: Automatically generate and optimize project images
- **Responsive Design**: Mobile-friendly portfolio interface
- **Admin Dashboard**: Django admin interface for content management
- **Sitemap Support**: SEO-friendly sitemap generation

## Project Structure

```
abid_portfolio/
├── abid_portfolio/          # Project configuration
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── portfolio/               # Main application
│   ├── models.py            # Database models
│   ├── views.py             # View logic
│   ├── urls.py              # URL routing
│   ├── admin.py             # Admin configuration
│   ├── management/
│   │   └── commands/        # Custom Django commands
│   │       ├── create_ai_blog_post.py
│   │       ├── generate_project_images.py
│   │       └── populate_data.py
│   ├── templates/           # HTML templates
│   └── templatetags/        # Custom template filters
├── media/                   # User-uploaded media files
├── static/                  # Static files (CSS, JS)
└── manage.py                # Django management utility
```

## Models

- **Profile**: User profile information and bio
- **SkillCategory**: Categories for organizing skills
- **Skill**: Individual skills with proficiency levels
- **Education**: Educational background
- **Project**: Portfolio projects with images
- **ProjectImage**: Project showcase images
- **Blog**: Blog posts
- **BlogImage**: Blog post images
- **AboutSection**: About page sections

## Installation

### Prerequisites
- Python 3.11+
- pip or conda
- Virtual environment

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/abid4850/Abid-Portfolio.git
   cd abid_portfolio
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   # On Windows
   .venv\Scripts\activate
   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create environment file**:
   ```bash
   cp .env.example .env
   ```
   Update `.env` with your configuration

5. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```

7. **Populate initial data** (optional):
   ```bash
   python manage.py populate_data
   ```

8. **Run development server**:
   ```bash
   python manage.py runserver
   ```

Visit `http://localhost:8000` in your browser.

## Available Management Commands

### Create AI Blog Post
Generate a blog post using AI:
```bash
python manage.py create_ai_blog_post --title "Post Title" --tags "tag1,tag2"
```

### Generate Project Images
Automatically generate images for projects:
```bash
python manage.py generate_project_images
```

### Generate Section Images
Generate images for portfolio sections:
```bash
python manage.py generate_section_images
```

### Populate Data
Populate database with sample data:
```bash
python manage.py populate_data
```

### Attach Blog Images
Attach images to blog posts:
```bash
python manage.py attach_blog_images
```

## Configuration

### Environment Variables
Create a `.env` file in the project root:

```
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,portfolio.abidnexus.com
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
```

## Usage

### Admin Interface
Access the Django admin interface at `/admin/` with your superuser credentials to:
- Manage portfolio content
- Create and edit blog posts
- Upload project images
- Manage user profiles

### Adding Content
1. Go to `/admin/`
2. Add projects, blog posts, skills, and education
3. Upload associated images
4. Changes appear automatically on the frontend

## Deployment

See [deploy_django_on_hostinger_vps.md](deploy_django_on_hostinger_vps.md) for production deployment instructions on Hostinger VPS.

## Technologies Used

- **Django 5.2**: Web framework
- **Python 3.11+**: Programming language
- **Pillow**: Image processing
- **SQLite**: Database (development)
- **HTML/CSS/JavaScript**: Frontend

## Development

### Testing
```bash
python manage.py test
```

### Database Migrations
Create migrations:
```bash
python manage.py makemigrations
```

Apply migrations:
```bash
python manage.py migrate
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Contact

For inquiries about this portfolio or collaboration opportunities:
- **Email**: [Your Email]
- **Website**: https://portfolio.abidnexus.com

## Acknowledgments

- Django community for the excellent framework
- Pillow library for image processing
- All contributors and supporters

---

**Last Updated**: April 2026
