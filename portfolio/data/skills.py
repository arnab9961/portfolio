"""Skill groups as (title, lucide icon, items). No proficiency scores on purpose."""

SKILL_GROUPS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("Programming", "code", ("Python", "SQL", "C++", "C", "Java", "PHP")),
    (
        "AI / Machine Learning",
        "brain",
        (
            "Machine Learning",
            "Deep Learning",
            "Computer Vision",
            "Transfer Learning",
            "LLM Fine-tuning",
            "RAG",
            "Prompt Engineering",
            "TensorFlow",
            "PyTorch",
            "Keras",
            "Scikit-learn",
            "OpenCV",
            "Hugging Face",
        ),
    ),
    ("Backend", "server", ("FastAPI", "REST APIs", "SQLAlchemy")),
    (
        "MLOps / Infrastructure",
        "container",
        ("Docker", "Linux", "Nginx", "VPS Deployment", "Model Deployment", "CI/CD"),
    ),
    ("Automation", "workflow", ("n8n", "Workflow Automation")),
    ("Databases", "database", ("PostgreSQL", "Supabase", "FAISS", "Pinecone", "MySQL")),
)
