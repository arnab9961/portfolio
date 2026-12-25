"""Publications. Titles, authors, venues and years were checked against DOI records.

``summary`` is a plain-language description, not the publisher's abstract.
Leave ``pdf_url`` empty unless there is a PDF that may legally be shared.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Publication:
    title: str
    authors: tuple[str, ...]
    venue: str
    year: int
    doi: str
    summary: str
    award: str = ""
    award_url: str = ""
    tags: tuple[str, ...] = ()
    pdf_url: str = ""

    @property
    def url(self) -> str:
        return f"https://doi.org/{self.doi}"


SELF = "D. M. Rafiun Bin Masud"

PUBLICATIONS: tuple[Publication, ...] = (
    Publication(
        title="Deep Learning and Non-Contrast CT for Widespread Pancreatic Cancer Detection",
        authors=(
            SELF,
            "Sayed Fuad Al Labib",
            "Arpon Bhattacharjee",
            "Md. Mottakin Rahat",
            "K. M. Safin Kamal",
            "Ahmed Wasif Reza",
        ),
        venue="Innovations in Data Analytics, Lecture Notes in Networks and Systems (Springer), pp. 521–530",
        year=2025,
        doi="10.1007/978-981-96-6303-3_38",
        summary=(
            "Convolutional neural networks trained to detect pancreatic cancer "
            "in non-contrast CT scans, aimed at earlier screening without "
            "contrast agents."
        ),
        award="Best Paper Award, Springer ICIDA 2024",
        award_url=(
            "https://fse.ewubd.edu/achievement-details/"
            "cse-students-won-two-best-paper-awards-springer-icida-2024"
        ),
        tags=("Medical imaging", "Deep learning", "CNN"),
    ),
    Publication(
        title=(
            "ShrimpXNet: A Transfer Learning Framework for Shrimp Disease "
            "Classification with Augmented Regularization, Adversarial Training, "
            "and Explainable AI"
        ),
        authors=(
            "Israk Hasan Jone",
            SELF,
            "Promit Sarker",
            "Sayed Fuad Al Labib",
            "Nazmul Islam",
            "Farhad Billah",
        ),
        venue="2025 International Conference on Innovation and Intelligence for Informatics, Computing, and Technologies (3ICT), IEEE, pp. 1–6",
        year=2025,
        doi="10.1109/3ict68299.2025.11442114",
        summary=(
            "A transfer learning framework for shrimp disease classification "
            "that uses augmented regularisation and adversarial training for "
            "robustness, with Grad-CAM to show what drives each prediction."
        ),
        tags=("Transfer learning", "Adversarial training", "Explainable AI"),
    ),
    Publication(
        title=(
            "SFiNNet: Leveraging Transfer Learning and Explainable AI for "
            "Automated Small Fish Classification Enhanced via Adversarial "
            "Training and Augmented Regularization"
        ),
        authors=(
            "Farhad Billah",
            "Nazmul Islam",
            "Sayed Fuad Al Labib",
            "Promit Sarker",
            SELF,
            "Israk Hasan Jone",
        ),
        venue="2025 28th International Conference on Computer and Information Technology (ICCIT), IEEE, pp. 1250–1255",
        year=2025,
        doi="10.1109/ICCIT68739.2025.11491764",
        summary=(
            "A classification framework for small fish species combining "
            "transfer learning, adversarial training and augmented "
            "regularisation, with explainable AI for transparent predictions."
        ),
        tags=("Transfer learning", "Adversarial training", "Explainable AI"),
    ),
    Publication(
        title="Emerging Trends in Data Leakage Detection and Prevention: A Comprehensive Review",
        authors=("Nibbritta Niloy Sarker", "Amrita", SELF, "Avinash Kumar Sharma"),
        venue="Advances in IoT and Security with Computational Intelligence, Lecture Notes in Networks and Systems (Springer), pp. 503–514",
        year=2026,
        doi="10.1007/978-3-032-10386-4_38",
        summary=(
            "A review of recent approaches to detecting and preventing data "
            "leakage, including machine learning, anomaly detection, deep "
            "learning, deception tactics and blockchain."
        ),
        tags=("Security", "Review"),
    ),
)
