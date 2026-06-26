"""
Management command to seed the database with Prasanna BK's portfolio data.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from core.models import Profile, Skill, Experience, Project, Certification, Achievement


class Command(BaseCommand):
    help = 'Seed database with Prasanna BK portfolio data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding portfolio data...')

        # ── PROFILE ─────────────────────────────────────────────────
        Profile.objects.all().delete()
        Profile.objects.create(
            name="Prasanna B K",
            title="AI / ML Engineer · GenAI & LLM Systems · NLP & Deep Learning",
            tagline="Building intelligent systems that think, learn, and scale.",
            about_short="B.Tech Computer Science graduate (AI/ML specialization, CGPA 8.9/10) with end-to-end experience building production-grade Generative AI and NLP systems — from custom Transformer architectures trained from scratch to cloud-integrated RAG pipelines.",
            about_long="Published IEEE researcher, hackathon award winner, and Infosys Springboard alumni who translates complex AI concepts into measurable business outcomes. Targeting AI/ML Engineer, GenAI Developer, or NLP Engineer roles at MNC product and services companies.",
            email="prasanna.bk05@gmail.com",
            phone="+91-9448210069",
            location="Bengaluru, KA, India",
            github_url="https://github.com/Prasanna2277",
            linkedin_url="https://linkedin.com/in/prasanna-bk",
            cgpa="8.9/10",
            university="Alliance University, Bengaluru",
            degree="B.Tech, Computer Science & Engineering (Specialization: AI / Machine Learning)",
            grad_year="Dec 2022 – Jun 2026",
            meta_description="Prasanna BK - AI/ML Engineer specializing in GenAI, LLM Systems, NLP and Deep Learning. IEEE published researcher. Based in Bengaluru, India.",
        )
        self.stdout.write(self.style.SUCCESS('✔ Profile created'))

        # ── SKILLS ──────────────────────────────────────────────────
        Skill.objects.all().delete()
        skills_data = [
            ('ai_genai', 'LLMs', 95, True),
            ('ai_genai', 'Prompt Engineering', 92, True),
            ('ai_genai', 'RAG Systems', 90, True),
            ('ai_genai', 'LangChain', 88, True),
            ('ai_genai', 'ChromaDB', 85, False),
            ('ai_genai', 'Sentence Transformers', 84, False),
            ('ai_genai', 'Ollama', 86, False),
            ('ai_genai', 'Google Gemini AI', 88, False),
            ('ai_genai', 'Vector Databases', 85, False),
            ('nlp_dl', 'PyTorch', 90, True),
            ('nlp_dl', 'Transformer Architecture', 88, True),
            ('nlp_dl', 'TensorFlow', 85, False),
            ('nlp_dl', 'Keras', 84, False),
            ('nlp_dl', 'Seq2Seq', 85, False),
            ('nlp_dl', 'Attention Mechanism', 86, False),
            ('nlp_dl', 'LSTM', 84, False),
            ('nlp_dl', 'Language Modeling', 87, False),
            ('nlp_dl', 'Text Generation', 86, False),
            ('nlp_dl', 'NLP Pipelines', 88, False),
            ('ml_eval', 'CNN', 88, False),
            ('ml_eval', 'Model Evaluation & Iteration', 87, False),
            ('ml_eval', 'Data Augmentation', 82, False),
            ('ml_eval', 'Hyperparameter Tuning', 84, False),
            ('ml_eval', 'OpenCV', 80, False),
            ('languages', 'Python', 95, True),
            ('languages', 'JavaScript', 78, False),
            ('languages', 'Java', 72, False),
            ('languages', 'SQL', 80, False),
            ('languages', 'C / C++', 70, False),
            ('languages', 'HTML/CSS', 76, False),
            ('frameworks', 'FastAPI', 80, False),
            ('frameworks', 'Flask', 78, False),
            ('frameworks', 'Django', 82, False),
            ('frameworks', 'Node.js', 70, False),
            ('frameworks', 'Next.js', 70, False),
            ('frameworks', 'React.js', 68, False),
            ('frameworks', 'Streamlit', 88, False),
            ('databases', 'PostgreSQL', 78, False),
            ('databases', 'MySQL', 76, False),
            ('databases', 'SQLite', 80, False),
            ('databases', 'ChromaDB', 85, False),
            ('devops', 'Git', 88, False),
            ('devops', 'GitHub', 90, False),
            ('devops', 'Docker', 78, False),
            ('devops', 'GitHub Actions (CI/CD)', 76, False),
            ('devops', 'Linux', 80, False),
            ('devops', 'Google Colab', 88, False),
            ('cs_fundamentals', 'DSA', 84, False),
            ('cs_fundamentals', 'OOP', 88, False),
            ('cs_fundamentals', 'REST APIs', 86, False),
            ('cs_fundamentals', 'DBMS', 80, False),
            ('cs_fundamentals', 'Operating Systems', 78, False),
            ('cs_fundamentals', 'Computer Networks', 76, False),
        ]
        for i, (cat, name, prof, featured) in enumerate(skills_data):
            Skill.objects.create(category=cat, name=name, proficiency=prof, is_featured=featured, order=i)
        self.stdout.write(self.style.SUCCESS('✔ Skills created'))

        # ── EXPERIENCE ──────────────────────────────────────────────
        Experience.objects.all().delete()
        Experience.objects.create(
            company="Infosys Springboard",
            role="Python Developer Intern — AI & Automation",
            duration="Feb 2025 – Mar 2025",
            location="Bengaluru (Remote)",
            is_current=False,
            order=0,
            description="""Engineered DealHunter, an AI-powered e-commerce automation platform integrating Google Gemini LLM via multi-step prompt engineering, achieving >90% structured-output accuracy and cutting manual data collection by ~60% across 5+ platforms.
Designed iterative prompt templates with chain-of-thought reasoning to elicit accurate, structured JSON responses from the Gemini model; rigorously evaluated output relevance on 500+ test queries.
Built multi-layer caching and error-recovery logic in Python + Playwright, improving scraper robustness and end-to-end processing throughput by ~40% over baseline.
Delivered a Streamlit export UI (CSV / JSON / Excel one-click download), reducing manual reporting overhead by 50%; maintained clean codebase via GitHub branching, PRs, and code reviews in a distributed team."""
        )
        self.stdout.write(self.style.SUCCESS('✔ Experience created'))

        # ── PROJECTS ────────────────────────────────────────────────
        Project.objects.all().delete()
        projects_data = [
            {
                'title': 'PersonalGPT — Continually Learning Local RAG Assistant',
                'subtitle': 'Qwen3-4B · Ollama · LangChain · ChromaDB · Sentence Transformers · Streamlit',
                'category': 'genai',
                'is_featured': True,
                'order': 0,
                'github_url': 'https://github.com/Prasanna2277',
                'tech_stack': 'Qwen3-4B · Ollama · LangChain · ChromaDB · Sentence Transformers · Streamlit · PyMuPDF',
                'description': """Built a fully offline, production-grade RAG system that continuously learns from user-uploaded PDFs without retraining — enabling a personal NotebookLM-style Q&A experience with multi-document reasoning and source citations.
Engineered the full LLM pipeline end-to-end: PDF extraction (PyMuPDF) → semantic chunking → embedding generation (Sentence Transformers) → vector storage (ChromaDB) → context-aware retrieval → Qwen3-4B inference via Ollama.
Developed a custom debug evaluation module measuring context precision per query; iterated on prompt strategies to minimize hallucinations, substantially improving retrieval precision and answer completeness.
Implemented a Watchdog-based real-time file automation system detecting newly added PDFs and re-ingesting them automatically — zero-touch knowledge base expansion requiring no manual intervention.""",
            },
            {
                'title': 'Neural Network Chatbot from Scratch',
                'subtitle': 'Mini-GPT Transformer + Seq2Seq Architectures',
                'category': 'nlp',
                'is_featured': True,
                'order': 1,
                'github_url': 'https://github.com/Prasanna2277',
                'tech_stack': 'PyTorch · NLP · Transformers · Seq2Seq · LSTM · Bahdanau Attention · Deep Learning',
                'description': """Architected an end-to-end NLP chatbot pipeline entirely from scratch in PyTorch — custom tokenizer, vocabulary management, training loop, and CLI inference — without external APIs or pretrained weights.
Built and systematically benchmarked three architectures: LSTM Seq2Seq, Seq2Seq with Bahdanau Attention mechanism, and a Mini-GPT Transformer with self-attention — analyzing trade-offs in convergence speed, response coherence, and computational cost.
Implemented advanced text-generation strategies — Greedy Search, Beam Search, Top-k Sampling, and Nucleus (Top-p) Sampling — with configurable decoding parameters to control diversity-quality trade-offs.
Designed a complete training pipeline with dataset preprocessing, checkpoint save/load (AdamW optimizer), and an interactive command-line chatbot supporting hot-swappable decoding strategies.""",
            },
            {
                'title': 'Food Waste Detection Using CNN',
                'subtitle': 'Published — IEEE SCEECS 2025',
                'category': 'ml',
                'is_featured': True,
                'order': 2,
                'github_url': 'https://github.com/Prasanna2277/Food_waste_detection_training_program',
                'tech_stack': 'TensorFlow · Keras · OpenCV · CNN · Python · Data Augmentation',
                'publication': 'IEEE SCEECS 2025',
                'description': """Designed and trained a CNN image classifier achieving ~92% test accuracy across 4 food-waste categories; applied evidence-based preprocessing (64×64 resizing, normalization, augmentation) to improve model generalization and reduce overfitting.
Conducted rigorous misclassification analysis; iteratively refined CNN architecture and hyperparameters — mirroring GenAI quality-monitoring workflows with structured evaluation loops.
Research paper peer-reviewed, accepted, and presented at IEEE SCEECS 2025 — demonstrating ability to carry an AI project from ideation through formal technical publication.""",
            },
            {
                'title': 'DealHunter — AI-Powered E-Commerce Automation',
                'subtitle': 'Google Gemini AI · Python · Playwright · Streamlit',
                'category': 'genai',
                'is_featured': False,
                'order': 3,
                'github_url': 'https://github.com/Prasanna2277',
                'tech_stack': 'Google Gemini AI · Python · Playwright · Streamlit · Chain-of-Thought Prompting',
                'description': """AI-powered e-commerce automation platform integrating Google Gemini LLM via multi-step prompt engineering, achieving >90% structured-output accuracy and cutting manual data collection by ~60% across 5+ platforms.
Designed iterative prompt templates with chain-of-thought reasoning to elicit accurate, structured JSON responses from the Gemini model; evaluated on 500+ test queries.
Built multi-layer caching and error-recovery logic improving scraper robustness and end-to-end throughput by ~40%; delivered a Streamlit export UI reducing reporting overhead by 50%.""",
            },
            {
                'title': 'Service Sphere — Multi-Client Service Platform',
                'subtitle': 'Django · MySQL · JavaScript · CI/CD',
                'category': 'web',
                'is_featured': False,
                'order': 4,
                'github_url': 'https://github.com/Prasanna2277/Team-Leveling',
                'tech_stack': 'Django · MySQL · JavaScript · GitHub Actions · CI/CD',
                'description': """Built at Alliance Techathon (Runner-Up) — a multi-client service platform with real-time booking and payment flows.
Optimized queries to reduce backend response time by ~40% in local benchmarking; implemented efficient DB schema for concurrent bookings.
Demonstrated ability to design scalable flows and efficient query handling under 24-hour hackathon pressure.""",
            },
        ]
        for pd in projects_data:
            Project.objects.create(**pd)
        self.stdout.write(self.style.SUCCESS('✔ Projects created'))

        # ── CERTIFICATIONS ───────────────────────────────────────────
        Certification.objects.all().delete()
        certs = [
            ('Oracle Cloud Infrastructure 2025 — Data Science Professional', 'Oracle', 'Sep 2025', 0),
            ('The Complete Full-Stack Web Development Bootcamp (MERN)', 'Udemy', 'Apr 2025', 1),
            ('Python Foundation Certification', 'Infosys Springboard', 'Aug 2024', 2),
            ('Data Structures', 'UC San Diego via Coursera', 'Mar 2024', 3),
        ]
        for name, issuer, date, order in certs:
            Certification.objects.create(name=name, issuer=issuer, date=date, order=order)
        self.stdout.write(self.style.SUCCESS('✔ Certifications created'))

        # ── ACHIEVEMENTS ─────────────────────────────────────────────
        Achievement.objects.all().delete()
        Achievement.objects.create(
            title="Runner-Up — Alliance Techathon (FacePrep)",
            description="Competed against 100+ teams in a 24-hour AI/coding hackathon; built and shipped Service Sphere within the time limit — demonstrating speed, teamwork, and technical execution under pressure.",
            date="May 2025",
            order=0,
        )
        Achievement.objects.create(
            title="Published Research — IEEE SCEECS 2025",
            description="Peer-reviewed international conference paper: 'Food Waste Detection Using CNN' — demonstrating end-to-end AI research capability from ideation to formal publication.",
            date="2025",
            order=1,
        )
        self.stdout.write(self.style.SUCCESS('✔ Achievements created'))

        self.stdout.write(self.style.SUCCESS('\n✅ Database seeded successfully! Portfolio is ready.'))
