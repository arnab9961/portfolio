"""The project showcase. Add a ``Project`` to ``PROJECTS`` to publish it.

Leave ``repo_url``, ``demo_url`` and ``image`` empty unless they are real: the
matching button or screenshot is then hidden. Screenshots go in
``assets/projects/`` and are referenced as ``/projects/<file>``.
Each project also gets a detail page at ``/work/<slug>``.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Project:
    slug: str
    title: str
    category: str
    summary: str
    overview: tuple[str, ...]
    stack: tuple[str, ...]
    icon: str = "code"
    highlights: tuple[str, ...] = ()
    metrics: tuple[tuple[str, str], ...] = ()
    metrics_note: str = ""
    note: str = ""
    repo_url: str = ""
    demo_url: str = ""
    image: str = ""
    image_alt: str = ""
    featured: bool = True


PROJECTS: tuple[Project, ...] = (
    Project(
        slug="postmaster-ai",
        title="Postmaster AI",
        category="Conversational AI",
        icon="messages_square",
        summary="A Bengali AI assistant designed to generate natural, context-aware responses.",
        overview=(
            "Postmaster AI is a Bengali-language assistant. The aim is replies "
            "that read naturally in Bengali and take the context of the "
            "conversation into account.",
        ),
        highlights=(
            "Bengali-first response generation.",
            "Context-aware replies using Llama / Qwen family models.",
            "Served through a FastAPI application layer.",
        ),
        stack=("Python", "FastAPI", "LLMs", "Llama / Qwen"),
    ),
    Project(
        slug="bd-law-ai",
        title="BD Law AI",
        category="Legal knowledge retrieval",
        icon="scale",
        summary="An AI-powered assistant that makes Bangladeshi legal information easier to reach.",
        overview=(
            "BD Law AI answers questions about Bangladesh's laws and rights. A "
            "FastAPI backend retrieves relevant passages from a processed law "
            "dataset and passes them to a language model to compose the answer.",
        ),
        highlights=(
            "AI-powered question answering.",
            "FastAPI backend with a separate retrieval service.",
            "Knowledge retrieval over a processed corpus of laws.",
        ),
        stack=("Python", "FastAPI", "RAG", "BM25", "Hugging Face"),
        note=(
            "An informational tool, not legal advice. Its legal accuracy has "
            "not been independently verified."
        ),
        repo_url="https://github.com/arnab9961/bangladesh-legal-rights-acts",
        demo_url="https://bangladesh-legal-rights-acts.vercel.app",
    ),
    Project(
        slug="sunset-monthly-tracker",
        title="Sunset Monthly Tracker",
        category="Full-stack engineering",
        icon="chart_column",
        summary="A business performance and monthly reporting application with role-based access.",
        overview=(
            "A full-stack application for tracking business performance month "
            "by month. A FastAPI and SQLAlchemy backend on PostgreSQL serves a "
            "Next.js and TypeScript frontend, containerised with Docker.",
        ),
        highlights=(
            "User authentication.",
            "Role-based permissions.",
            "Monthly performance tracking.",
            "Reporting.",
            "Administrative management.",
        ),
        stack=("FastAPI", "Python", "SQLAlchemy", "PostgreSQL", "Next.js", "TypeScript", "Docker"),
    ),
    Project(
        slug="quran-pronunciation",
        title="Qur'an Pronunciation App",
        category="Speech AI",
        icon="audio_lines",
        summary="An AI-assisted application for practising Arabic pronunciation.",
        overview=(
            "Combines speech recognition, a language model and speech synthesis "
            "to give learners feedback on their Arabic pronunciation.",
        ),
        highlights=(
            "Speech-to-text with Whisper on Groq.",
            "LLM-assisted analysis and feedback.",
            "Reference audio with Piper text-to-speech.",
        ),
        stack=("Python", "Groq Whisper", "LLM integration", "Piper TTS", "FastAPI"),
    ),
    Project(
        slug="fruit-stage-classification",
        title="Fruit Growth Stage Classification",
        category="Computer vision research",
        icon="scan_eye",
        summary="Classifying apple plum growth stages from field images, across five stages.",
        overview=(
            "Research and development on recognising the growth stage of apple "
            "plum (Ball Shundari) fruit: bud, flower, early fruit, mature fruit "
            "and ripened fruit.",
        ),
        highlights=(
            "Curated agricultural image dataset.",
            "Preprocessing pipelines and CNN architectures for classification "
            "and bounding-box detection.",
        ),
        stack=("Python", "TensorFlow", "Keras", "OpenCV", "Streamlit"),
        metrics=(
            ("701", "images"),
            ("5", "growth stages"),
            ("53.9%", "mAP"),
            ("65%", "precision"),
            ("50.9%", "recall"),
        ),
        metrics_note="Reported experimental results.",
        repo_url="https://github.com/arnab9961/Ball-Shundari",
    ),
    Project(
        slug="rag-applications",
        title="RAG Applications",
        category="Knowledge retrieval",
        icon="database_zap",
        summary="Retrieval applications that ground LLM answers in a knowledge base.",
        overview=(
            "A line of work on retrieval-augmented generation: embedding "
            "documents, indexing them in a vector store and supplying the "
            "relevant context to a language model.",
        ),
        highlights=(
            "Embedding-based semantic search.",
            "Vector indexes with FAISS and Pinecone.",
            "LLM answers grounded in retrieved context.",
        ),
        stack=("Python", "FAISS", "Pinecone", "LLMs", "Embeddings"),
    ),
    Project(
        slug="manifex",
        title="MANIFEX Paragraph Evaluator",
        category="NLP",
        featured=False,
        summary="An NLP engine that scores sentence structure, grammar, vocabulary and writing quality.",
        overview=(
            "Evaluates sentence structure, grammar, vocabulary richness and "
            "overall writing quality with automated scoring.",
        ),
        stack=("NLP", "LLM", "Docker"),
        demo_url="https://manifex.org",
    ),
    Project(
        slug="piper-tts-server",
        title="Piper TTS Inference Server",
        category="Speech AI",
        featured=False,
        summary="A containerised neural text-to-speech server with REST endpoints.",
        overview=(
            "A FastAPI server for Piper text-to-speech with multiple voices, "
            "audio streaming and Docker deployment.",
        ),
        stack=("Piper TTS", "FastAPI", "Docker", "REST API"),
        repo_url="https://github.com/arnab9961/piper_tts",
    ),
    Project(
        slug="image-enhancement",
        title="DFT Image Prep & Enhancement",
        category="Image processing",
        featured=False,
        summary="Super-resolution, background removal and automatic trimming behind an API.",
        overview=(
            "An image preparation service that performs super-resolution, "
            "background removal and automatic trimming.",
        ),
        stack=("Python", "FastAPI", "Docker"),
        repo_url="https://github.com/arnab9961/Upscayl_enhanced_image",
    ),
    Project(
        slug="movie-recommender",
        title="Movie Recommendation Engine",
        category="Machine learning",
        featured=False,
        summary="A recommender combining content similarity with collaborative filtering.",
        overview=(
            "A dual-engine recommender using content-based cosine similarity and "
            "collaborative-filtering matrix factorisation.",
        ),
        stack=("Python", "Scikit-learn", "Collaborative filtering"),
        repo_url="https://github.com/arnab9961/movie_recommend_system",
    ),
)

FEATURED = tuple(p for p in PROJECTS if p.featured)
MORE_WORK = tuple(p for p in PROJECTS if not p.featured)
