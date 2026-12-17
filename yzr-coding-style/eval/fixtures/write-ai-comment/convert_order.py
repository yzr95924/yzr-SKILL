ART_FORMAT = "ART"
MLS_FORMAT = "MLS"


def convert_order(order, convert):
    art_order = convert(order, ART_FORMAT)
    return convert(art_order, MLS_FORMAT)
