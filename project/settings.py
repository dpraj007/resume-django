from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "django-insecure-vtk4y7=b=(a**pvuqt29l#qy*7ewem7#3=fo1tamx6350t$5^k"
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "0.0.0.0"]
INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "resume",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]
ROOT_URLCONF = "project.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "project" / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
            ],
        },
    },
]
WSGI_APPLICATION = "project.wsgi.application"
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"
STATICFILES_DIRS = [
    BASE_DIR / "project" / "static",
]
RESUME_DATA = {
    "name": "Dhairyasheel Patil",
    "title": "AI/ML Engineer & Computer Science Graduate Student",
    "location": "New York, NY, US",
    "email": "dp3979@nyu.edu",
    "phone": "+1 929 877-6648",
    "links": [
        {"label": "GitHub", "url": "https://github.com/dpraj007"},
        {"label": "LinkedIn", "url": "https://linkedin.com/in/dhairyasheel-patil-1013b199"},
    ],
    "summary": "AI/ML Engineer with expertise in multi-modal VQA systems, large language models, and full-stack development. Experienced in building production-scale AI systems serving 50K+ users.",
    "skills": {
        "Programming Languages": ["Python", "Java", "JavaScript", "TypeScript", "SQL", "Bash", "C++"],
        "AI/ML & Data": ["PyTorch", "Scikit-learn", "NLTK", "Pandas", "NumPy", "Matplotlib", "Seaborn", "Langchain", "LlamaIndex", "CrewAI"],
        "Cloud & DevOps": ["AWS (S3, Lambda, OpenSearch, API Gateway, DynamoDB, EKS, CloudFormation)", "Docker", "Kubernetes", "Azure AI"],
        "Frameworks & Tools": ["React", "Vue.js", "Django", "Flask", "FastAPI", "PostgreSQL", "Redis", "GitHub Actions", "Heroku"],
        "Technologies": ["AI/ML", "GEN AI", "VLM", "GUI Automation", "RESTful APIs", "Web Scraping", "Prompt Engineering"],
    },
    "experience": [
        {
            "role": "AI Engineering Research Intern",
            "company": "Decompute",
            "location": "New York, NY, US",
            "start": "May 2025",
            "end": "August 2025",
            "bullets": [
                "Architected Confluence+image+web VQA stack using Qwen 1.7B + RAG pipeline; improved F1 by 40% and reduced latency by 95%",
                "Built React TypeScript frontend for Blackbird VQA agent and designed RAG testing suite using dummy knowledgebases and open datasets",
                "Built multipass, multi-agent pipeline producing 10-page citation-linked reports in <60s with 98% citation fidelity, cutting analyst effort 4h→50m",
                "Enhanced Korean VQA accuracy 52→78% and grounding mIoU +27 pp via SimVG + TWIST LoRA on RefCOCO-KR",
                "Engineered full-stack solution with CRUD operations, isolated knowledgebase creation, per-KB RAG pipelines, boosting throughput 3× and reducing latency 60%",
            ],
        },
        {
            "role": "AI/ML Intern",
            "company": "KissanAI",
            "location": "Remote, India",
            "start": "August 2023",
            "end": "July 2024",
            "bullets": [
                "Fine-tuned Llama2 7B on 1.2M GPT-4-distilled images using 4×A100 GPUs; doubled macro-F1 0.38→0.76 and served 83% top-1 diagnoses to 50K farmers",
                "Deployed Twilio+AssemblyAI phone hotline handling 25K monthly calls at 92% CSAT, replacing four support staff",
                "Ran yt-dlp+Whisper+GPT-4 over 6TB YouTube footage; achieved 91% fact accuracy via Python multiprocessing on 64 cores",
                "Topic-clustered 3.2M call-center logs (BERTopic) and injected context via RAG, lifting helpfulness +17 pp",
                "Built CoT-guided query writer with syntax/semantic guards; real-time market data served in <150ms, 6× daily usage",
            ],
        },
        {
            "role": "AI/ML Intern",
            "company": "Appexigo",
            "location": "Remote, India",
            "start": "March 2023",
            "end": "August 2023",
            "bullets": [
                "Created OCR+LLM pipeline extracting ads from text and image PDFs at 30 docs/min (+10×) with 87% entity F1; output drives 400K weekly alerts",
                "Implemented Pinecone, ChromaDB, and FAISS hybrid index; recommendation CTR 14→17.5% (+25%)",
                "Containerised parser/recommender into 3 gRPC microservices on AWS Fargate, sustaining 99.99% uptime at $280 per month",
            ],
        },
    ],
    "education": [
        {"degree": "Master of Science in Computer Science", "school": "New York University", "year": "Present", "gpa": "4.0/4.0"},
        {"degree": "Bachelor of Science in Data Science and Applications", "school": "Indian Institute of Technology Madras", "year": "April 2024"},
        {"degree": "Bachelor of Engineering in Computer Engineering", "school": "Savitribai Phule Pune University", "year": "May 2023", "gpa": "3.7/4.0"},
    ],
}