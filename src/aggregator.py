from collections import Counter

def aggregate_results(analysis):
    """
    analysis: output of analyze_responses()
    returns combined patterns
    """

    theme_counter = Counter()
    keyword_counter = Counter()
    keyword_positions = {}

    for model, data in analysis.items():

        # Count themes
        for theme in data["themes"]:
            theme_counter[theme] += 1

        # Count keywords
        for keyword, stats in data["keywords"].items():
            keyword_counter[keyword] += stats["count"]

            pos = stats["first_position"]
            if pos != -1:
                if keyword not in keyword_positions:
                    keyword_positions[keyword] = []
                keyword_positions[keyword].append(pos)

    # Average position
    avg_positions = {}
    for kw, positions in keyword_positions.items():
        avg_positions[kw] = sum(positions) / len(positions)

    return {
        "common_themes": theme_counter.most_common(),
        "keyword_frequency": keyword_counter,
        "keyword_avg_position": avg_positions
    }


# Test file alone
if __name__ == "__main__":
    sample_analysis = {
        "chatgpt": {
            "themes": ["pricing", "location"],
            "keywords": {
                "rent in koramangala": {"count": 2, "first_position": 0}
            }
        },
        "gemini": {
            "themes": ["location", "amenities"],
            "keywords": {
                "rent in koramangala": {"count": 1, "first_position": 10}
            }
        }
    }

    print(aggregate_results(sample_analysis))
