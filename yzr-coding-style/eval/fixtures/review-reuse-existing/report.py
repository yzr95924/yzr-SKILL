def format_columns(columns):
    normalized = []
    for column in columns:
        words = column.lower().split()
        normalized.append(" ".join(words))
    return normalized
