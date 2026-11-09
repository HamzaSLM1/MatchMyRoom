"""Decision-tree reranking trained on synthetic questionnaire pairs."""

import logging
import random
from functools import lru_cache

from sklearn.tree import DecisionTreeClassifier

logger = logging.getLogger(__name__)

FIELDS = ("sleepSchedule", "cleanliness", "noise", "guests", "study", "budget", "location")
TRAINING_SEED = 2026


def _pair_features(first, second):
    features = []
    for field in FIELDS:
        left, right = first.get(field), second.get(field)
        present = left is not None and right is not None
        features.extend((int(present and left == right), int(not present)))
    return features


@lru_cache(maxsize=1)
def _model():
    rng = random.Random(TRAINING_SEED)
    features, labels = [], []
    for _ in range(2000):
        first = {field: rng.randrange(4) for field in FIELDS}
        second = {
            field: first[field] if rng.random() < 0.5 else rng.randrange(4)
            for field in FIELDS
        }
        pair = _pair_features(first, second)
        features.append(pair)
        labels.append(int(sum(pair[::2]) >= 4))

    model = DecisionTreeClassifier(max_depth=7, min_samples_leaf=5, random_state=TRAINING_SEED)
    return model.fit(features, labels)


def rerank_score(base_score, first, second):
    """Blend the existing score with the decision tree's synthetic-label probability."""
    features = _pair_features(first, second)
    if base_score <= 0 or len(FIELDS) - sum(features[1::2]) < 2:
        return base_score

    try:
        model_score = 100 * float(_model().predict_proba([features])[0, 1])
    except (ValueError, RuntimeError, FloatingPointError):
        logger.warning("Decision-tree matcher unavailable; preserving rule score", exc_info=True)
        return base_score

    return round(0.85 * base_score + 0.15 * model_score, 1)
