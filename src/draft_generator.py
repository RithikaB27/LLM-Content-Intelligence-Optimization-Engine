def generate_draft(patterns):
    """
    patterns: output of aggregate_results()
    returns final optimized content string
    """

    keywords_sorted = sorted(
        patterns["keyword_avg_position"].items(),
        key=lambda x: x[1]
    )

    primary_keyword = keywords_sorted[0][0]

    themes = [theme for theme, count in patterns["common_themes"]]

    content = []

    # Title
    content.append(f"{primary_keyword.title()} – Complete Guide")

    # Intro
    content.append(
        f"{primary_keyword} is highly popular among professionals and families "
        "because of excellent connectivity, modern infrastructure, and a wide "
        "range of housing options."
    )

    # Property Types
    content.append("\nProperty Types Available")
    content.append(
        "You can find 1BHK, 2BHK, 3BHK, and studio apartments along with premium residences."
    )

    # Pricing
    content.append("\nPricing Trends")
    content.append(
        "Rental prices vary based on size, furnishing, and location within the locality."
    )

    # Amenities
    content.append("\nAmenities & Facilities")
    content.append(
        "Most apartments offer parking, lift, power backup, security, and gym facilities."
    )

    # Connectivity
    content.append("\nConnectivity & Location Advantages")
    content.append(
        "Koramangala has excellent road connectivity and easy access to metro stations, "
        "IT parks, restaurants, and shopping hubs."
    )

    # Keyword Placement
    content.append(
        f"\nIf you are searching for flats for rent in koramangala or an apartment for rent in koramangala, "
        f"this locality offers options for every budget and lifestyle."
    )

    return "\n".join(content)


# Test file alone
if __name__ == "__main__":
    sample_patterns = {
        "keyword_avg_position": {
            "rent in koramangala": 2,
            "flats for rent in koramangala": 5
        },
        "common_themes": [("location", 3), ("pricing", 2), ("amenities", 2)]
    }

    print(generate_draft(sample_patterns))
