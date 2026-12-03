def parse_query(query):

    tokens = query.split()
    parameters = {}
    for token in tokens:
        if ':' not in token:
            print(f"Warning: token invalid '{token}', skipping")
            continue
        key, value = token.split(":", 1)
        parameters[key] = value
    return parameters
