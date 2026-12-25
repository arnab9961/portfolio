"""Work and volunteer history, newest first.

Leave ``period`` or ``highlights`` empty when unverified: the card simply omits
them. Set ``published=False`` to keep an entry in the file but off the site.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Experience:
    role: str
    organisation: str
    period: str = ""
    location: str = ""
    highlights: tuple[str, ...] = ()
    kind: str = "Work"
    published: bool = True


EXPERIENCE: tuple[Experience, ...] = (
    Experience(
        role="AI Engineer",
        organisation="SM Technology",
        period="March 2025 – Present",
        location="Dhaka, Bangladesh",
        highlights=(
            "Design and development of scalable AI backend systems with Python "
            "and FastAPI for web and mobile applications.",
            "Work across LLMs, retrieval-augmented generation, NLP, computer "
            "vision and AI-driven automation.",
            "Building production-ready, maintainable AI solutions for "
            "real-world deployment.",
        ),
    ),
    # TODO(confirm): Betopia is not listed in the CV. Add dates and duties here.
    Experience(role="AI Engineer / Developer", organisation="Betopia"),
    Experience(
        role="Research Assistant",
        organisation="East West University",
        period="January 2026 – Present",
        location="Dhaka, Bangladesh",
        highlights=(
            "Completed a four-member capstone project supervised by Dr. Md. "
            "Sawkat Ali, Associate Professor.",
            "Led project planning, task allocation, stakeholder communication "
            "and progress reporting.",
        ),
    ),
    Experience(
        role="IT Support Engineer",
        organisation="Taltola Dot Net",
        period="March 2021 – January 2022",
        location="Dhaka, Bangladesh",
        highlights=(
            "Managed network operations: configuration, installation, "
            "maintenance and upgrades.",
            "Monitored systems proactively to find and resolve performance issues.",
        ),
    ),
    Experience(
        role="Event Coordinator",
        organisation="IEEE Computer Society, East West University",
        period="January 2022 – August 2023",
        location="Dhaka, Bangladesh",
        highlights=(
            "Coordinated and organised technical events, workshops and student "
            "activities.",
        ),
        kind="Volunteer",
    ),
)
