from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100, default="Prasanna B K")
    title = models.CharField(max_length=200, default="AI / ML Engineer · GenAI & LLM Systems · NLP & Deep Learning")
    tagline = models.CharField(max_length=300, default="Building intelligent systems that think, learn, and scale.")
    about_short = models.TextField(default="B.Tech Computer Science graduate (AI/ML specialization, CGPA 8.9/10) with end-to-end experience building production-grade Generative AI and NLP systems.")
    about_long = models.TextField(default="From custom Transformer architectures trained from scratch to cloud-integrated RAG pipelines — I translate complex AI concepts into measurable business outcomes. Published IEEE researcher, hackathon award winner, and Infosys Springboard alumni.")
    email = models.EmailField(default="prasanna.bk05@gmail.com")
    phone = models.CharField(max_length=20, default="+91-9448210069")
    location = models.CharField(max_length=100, default="Bengaluru, KA, India")
    github_url = models.URLField(default="https://github.com/Prasanna2277")
    linkedin_url = models.URLField(default="https://www.linkedin.com/in/prasanna-b-k/")
    resume_url = models.URLField(blank=True, null=True)
    cgpa = models.CharField(max_length=20, default="8.9/10")
    university = models.CharField(max_length=200, default="Alliance University, Bengaluru")
    degree = models.CharField(max_length=300, default="B.Tech, Computer Science & Engineering (AI/ML)")
    grad_year = models.CharField(max_length=20, default="Dec 2022 – Jun 2026")
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    meta_description = models.TextField(default="Prasanna BK - AI/ML Engineer specializing in GenAI, LLM Systems, NLP and Deep Learning. Based in Bengaluru.")

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.name


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('ai_genai', 'AI / GenAI'),
        ('nlp_dl', 'NLP & Deep Learning'),
        ('ml_eval', 'ML & Evaluation'),
        ('languages', 'Languages'),
        ('frameworks', 'Frameworks'),
        ('databases', 'Databases'),
        ('devops', 'DevOps & Tools'),
        ('cs_fundamentals', 'CS Fundamentals'),
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(default=85, help_text="0-100")
    order = models.IntegerField(default=0)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['category', 'order', 'name']

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class Experience(models.Model):
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    order = models.IntegerField(default=0)
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ['order', '-is_current']

    def __str__(self):
        return f"{self.role} @ {self.company}"

    def get_bullet_points(self):
        return [line.strip() for line in self.description.split('\n') if line.strip()]


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('genai', 'GenAI / LLM'),
        ('nlp', 'NLP / Deep Learning'),
        ('ml', 'Machine Learning'),
        ('web', 'Web Development'),
        ('research', 'Research'),
    ]
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    description = models.TextField()
    tech_stack = models.CharField(max_length=500, help_text="Comma-separated list")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='genai')
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    publication = models.CharField(max_length=200, blank=True, help_text="e.g. IEEE SCEECS 2025")

    class Meta:
        ordering = ['order', '-is_featured']

    def __str__(self):
        return self.title

    def get_tech_list(self):
        return [t.strip() for t in self.tech_stack.split('·') if t.strip()] or \
               [t.strip() for t in self.tech_stack.split(',') if t.strip()]

    def get_bullet_points(self):
        return [line.strip() for line in self.description.split('\n') if line.strip()]


class Certification(models.Model):
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200)
    date = models.CharField(max_length=50)
    url = models.URLField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} — {self.issuer}"


class Achievement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.CharField(max_length=50, blank=True)
    url = models.URLField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} — {self.subject} ({self.created_at.strftime('%Y-%m-%d')})"
