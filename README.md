# Prasanna BK — Portfolio Website

A stunning, modern Django portfolio website with full admin panel for managing all content.

## 🚀 Tech Stack
- **Backend:** Django 4.2
- **Frontend:** Vanilla HTML/CSS/JS (Space Grotesk + Sora + JetBrains Mono fonts)
- **Static Files:** WhiteNoise
- **Server:** Gunicorn
- **DB:** SQLite (works perfectly on Render free tier)

---

## ⚡ Deploy to Render (Step-by-Step)

### 1. Push to GitHub
```bash
cd portfolio_project
git init
git add .
git commit -m "Initial portfolio commit"
git remote add origin https://github.com/YOUR_USERNAME/portfolio.git
git push -u origin main
```

### 2. Create Render Web Service
1. Go to [render.com](https://render.com) → **New** → **Web Service**
2. Connect your GitHub repo
3. Set these settings:
   - **Environment:** Python
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn portfolio.wsgi:application --bind 0.0.0.0:$PORT`
4. Add Environment Variables:
   - `SECRET_KEY` → Generate a random 50-char string
   - `DEBUG` → `False`

### 3. Make build.sh executable
```bash
chmod +x build.sh
git add build.sh
git commit -m "Make build script executable"
git push
```

### 4. First Deploy
Render will:
- Install dependencies
- Collect static files
- Run migrations
- Auto-seed your data (Profile, Skills, Projects, etc.)

---

## 🔐 Admin Panel

After deployment, visit: `https://your-site.onrender.com/admin/`

Create a superuser locally:
```bash
python manage.py createsuperuser
```

Or on Render Shell:
```bash
python manage.py createsuperuser
```

### What you can manage via Admin:
| Section | What you can update |
|---------|-------------------|
| **Profile** | Name, bio, links, email, CGPA |
| **Projects** | Add/edit/delete projects, mark as featured |
| **Skills** | Add skills by category, mark featured |
| **Experience** | Work history, bullet points |
| **Certifications** | Add new certs |
| **Achievements** | Awards, publications |
| **Contact Messages** | Read messages from visitors |

---

## 💻 Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Seed with Prasanna's data
python manage.py seed_data

# Create admin user
python manage.py createsuperuser

# Run server
python manage.py runserver
```

Visit: http://127.0.0.1:8000
Admin: http://127.0.0.1:8000/admin

---

## 📁 Project Structure
```
portfolio_project/
├── portfolio/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/               # Main app
│   ├── models.py       # All data models
│   ├── views.py        # Page views
│   ├── admin.py        # Admin customization
│   ├── urls.py
│   ├── templates/core/home.html
│   └── management/commands/seed_data.py
├── static/
│   ├── css/main.css    # All styles
│   └── js/main.js      # Interactions
├── requirements.txt
├── build.sh            # Render build script
├── render.yaml
└── manage.py
```

---

## 🎨 Design Features
- Dark space theme with electric blue + violet accents
- Animated particle system in hero
- Role text cycler (AI Systems → GenAI Apps → RAG Pipelines...)
- Scroll-reveal animations
- Project filter by category
- AJAX contact form
- Active nav highlighting on scroll
- Fully responsive (mobile → 4K)
- Reduced motion support

---

## 🛠 Customization

### Update Your Info
1. Go to `/admin/` → **Profile** → Edit
2. Update name, bio, links, CGPA

### Add a New Project
1. Go to `/admin/` → **Projects** → Add Project
2. Fill title, description (one bullet per line), tech stack (comma or · separated)
3. Mark **is_featured** to show in the featured row
4. Save → live on your site immediately

### Add Skills
Go to `/admin/` → **Skills** → Add Skill
Categories: AI/GenAI, NLP & DL, ML & Evaluation, Languages, Frameworks, Databases, DevOps

---

Built with ❤️ for Prasanna B K's LinkedIn portfolio link.
