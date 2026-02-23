import re

KEYWORDS = [
    "rent in koramangala",
    "flats for rent in koramangala",
    "apartment for rent in koramangala"
]

THEME_KEYWORDS = {
    "pricing": ["price", "rent", "cost", "budget", "₹"],
    "amenities": ["parking", "gym", "lift", "security", "power backup"],
    "location": ["koramangala", "bangalore", "area", "locality"],
    "connectivity": ["metro", "bus", "road", "it park", "tech hub"],
    "property_types": ["1bhk", "2bhk", "3bhk", "studio", "villa", "apartment", "flat"]
}


def count_keyword(text, keyword):
    return text.lower().count(keyword.lower())


def first_position(text, keyword):
    return text.lower().find(keyword.lower())


def extract_themes(text):
    text_lower = text.lower()
    found_themes = []

    for theme, words in THEME_KEYWORDS.items():
        for word in words:
            if word in text_lower:
                found_themes.append(theme)
                break

    return found_themes


def analyze_responses(responses):
    """
    responses: dict of model -> text
    returns structured analysis
    """

    analysis = {}

    for model, text in responses.items():
        keyword_data = {}
        for kw in KEYWORDS:
            keyword_data[kw] = {
                "count": count_keyword(text, kw),
                "first_position": first_position(text, kw)
            }

        analysis[model] = {
            "keywords": keyword_data,
            "themes": extract_themes(text)
        }

    return analysis


# Test analyzer alone
if __name__ == "__main__":
    sample = {
        "chatgpt": "Rent in Koramangala is affordable. Many flats for rent in koramangala are available near metro.",
        "gemini": "Looking for apartment for rent in koramangala with parking and gym.",
        "aimode": "Koramangala has many 1BHK and 2BHK apartments."
    }

    result = analyze_responses(sample)
    print(result)
