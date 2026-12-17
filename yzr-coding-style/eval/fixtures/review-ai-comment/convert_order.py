ART_FORMAT = "ART"
MLS_FORMAT = "MLS"


def convert_order(order, convert):
    # MLS→ART→MLS / MLS → ART → MLS
    # External API requires MLS => ART => MLS before submission
    # ART rejects orders with any balance due, so fail before conversion
    if order["due"] > 0:
        raise ValueError("balance due")
    art_order = convert(order, ART_FORMAT)
    return convert(art_order, MLS_FORMAT)
