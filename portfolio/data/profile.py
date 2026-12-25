"""Personal details, links, About copy and education.

Edit this file to change who the site is about. No UI code needs to change.
Sources: the project brief, the published CV and arnab9961.github.io.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Link:
    label: str
    url: str
    icon: str  # "github", "linkedin", "researchgate" or a Lucide icon name


@dataclass(frozen=True)
class Profile:
    name: str
    short_name: str
    monogram: str
    headline: str
    tagline: str
    introduction: tuple[str, ...]
    location: str
    email: str
    photo: str
    cv_path: str
    seo_title: str
    seo_description: str


PROFILE = Profile(
    name="DM Rafiun Bin Masud",
    short_name="Rafiun",
    monogram="DM",
    headline="AI Engineer | Machine Learning | Python Backend | MLOps",
    tagline=(
        "Building intelligent applications, practical AI systems and scalable "
        "software solutions."
    ),
    introduction=(
        "I am an AI Engineer focused on building practical intelligent "
        "applications and scalable software solutions. My experience includes "
        "Python backend development, machine learning, computer vision, "
        "LLM-based applications, automation and deployment of "
        "production-oriented systems.",
        "I enjoy transforming complex technical ideas into useful, reliable and "
        "accessible applications.",
    ),
    location="Dhaka, Bangladesh",
    # Taken from the CV. Override with CONTACT_EMAIL; an empty value hides it.
    email="dmrafiun@gmail.com",
    # Path under assets/. Override with PROFILE_IMAGE; an empty value hides it.
    photo="/images/profile.webp",
    cv_path="/files/DM_Rafiun_Bin_Masud_CV.pdf",
    seo_title="DM Rafiun Bin Masud – AI Engineer",
    seo_description=(
        "DM Rafiun Bin Masud – AI Engineer specializing in Python, Machine "
        "Learning, Computer Vision, LLM applications, backend development and "
        "MLOps."
    ),
)

SOCIAL_LINKS: tuple[Link, ...] = (
    Link("GitHub", "https://github.com/arnab9961", "github"),
    Link("LinkedIn", "https://www.linkedin.com/in/arnab9961/", "linkedin"),
    Link(
        "ResearchGate",
        "https://www.researchgate.net/profile/Dm-Masud-2",
        "researchgate",
    ),
)

ABOUT_PARAGRAPHS: tuple[str, ...] = (
    "I studied Computer Science and Engineering at East West University, and "
    "most of what I do now sits where that training meets applied AI: taking a "
    "model or an idea and turning it into something people can actually use.",
    "At work that usually means Python backends with FastAPI, LLM features and "
    "retrieval-augmented generation, natural language processing, computer "
    "vision and the automation that ties them together. I care as much about "
    "the parts around the model (the API, the data handling, the container it "
    "ships in, the server it runs on) as about the model itself.",
    "My research has stayed close to computer vision: pancreatic cancer "
    "detection from non-contrast CT, transfer learning with explainable AI for "
    "aquaculture species, and growth-stage classification in fruit.",
)

FOCUS_AREAS: tuple[tuple[str, str, str], ...] = (
    ("brain", "AI & Machine Learning", "Model development, transfer learning and evaluation."),
    ("server", "Python backend", "FastAPI services and REST APIs behind web and mobile apps."),
    ("scan_eye", "Computer Vision", "Classification, detection and explainability."),
    ("message_square_text", "LLMs & RAG", "Assistants and retrieval over real documents."),
    ("container", "MLOps & deployment", "Docker, Nginx and VPS deployment of models and services."),
    ("workflow", "Automation", "Workflow automation that removes repetitive work."),
)

PHILOSOPHY = (
    "A model is only useful once someone can rely on it. I would rather ship a "
    "small system that is understandable, measurable and maintainable than a "
    "clever one nobody can run."
)


@dataclass(frozen=True)
class Education:
    degree: str
    institution: str
    period: str
    grade: str


EDUCATION = Education(
    degree="B.Sc. in Computer Science and Engineering",
    institution="East West University",
    period="08 September 2019 – 06 October 2024",
    grade="CGPA: 3.05 / 4.00",
)

CERTIFICATIONS: tuple[str, ...] = (
    "Data Analytics and Visualization Job Simulation, Accenture North America "
    "(via Forage), 2024",
)

LANGUAGES: tuple[str, ...] = ("Bengali (native)", "English (fluent)")
