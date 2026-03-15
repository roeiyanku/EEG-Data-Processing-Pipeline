def basic_preprocess(raw):
    raw = raw.copy()
    raw.filter(1.0, 40.0)
    return raw