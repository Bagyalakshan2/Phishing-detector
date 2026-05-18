def extract_features(url):
    return [
        len(url),
        int(url.startswith("http")),
        int("@" in url),
        sum(word in url.lower() for word in ["login", "secure", "verify", "bank"]),  # sensitive_words_count
        len(url.split("/")[1]) if "/" in url else 0,
        int("https" in url),
        url.count("."),
        url.count("-"),
        url.count("&"),
        url.count("|"),
        int("www" in url),
        int(".com" in url),
        url.count("_")
    ]