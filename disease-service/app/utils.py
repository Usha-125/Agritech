import random

DETAILS = [
    "Leaf Blight",
    "Powdery Mildew",
    "Healthy Plant",
    "Rust",
    "Early Blight",
]


def random_prediction():
    healthy = random.choice([True, False])
    detail = random.choice(DETAILS)
    return healthy, detail
