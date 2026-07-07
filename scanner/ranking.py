"""
Coin Ranking Engine
"""


def rank(results):

    return sorted(
        results,
        key=lambda coin: coin["score"],
        reverse=True
    )


def best_trade(results, minimum_score=70):

    ranked = rank(results)

    if not ranked:
        return None

    best = ranked[0]

    if best["score"] < minimum_score:
        return None

    if best["signal"] == "HOLD":
        return None

    return best