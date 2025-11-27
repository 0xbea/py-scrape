from urllib.parse import urlparse


def normalize_url(url):
    parsed = urlparse(url)
    # ParseResult(scheme='scheme', netloc='netloc', path='/path;parameters', params='',query='query', fragment='fragment')
    # not case sensitive: scheme, netloc
    normalized = parsed.netloc.lower()
    # case sensitive: path, params, query, fragment
    if not parsed.params and not parsed.query and not parsed.fragment:
        normalized += parsed.path.rstrip("/")
    else:
        normalized += parsed.path
        if parsed.params:
            normalized += ";" + parsed.params
        if parsed.query:
            normalized += "?" + parsed.query
        if parsed.fragment:
            normalized += "#" + parsed.fragment
    return normalized
