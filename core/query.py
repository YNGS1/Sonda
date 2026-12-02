query = input("Enter a search term: ")

def parse_query(query):

    tokens = query.split()
    parameters = {}
    for token in tokens:
       key, value = token.split(":", 1)
       parameters[key] = value
    return parameters

print(parse_query(query))
