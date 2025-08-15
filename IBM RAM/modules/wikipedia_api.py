import wikipedia
import wikipediaapi

# List of keywords related to educational content
EDUCATIONAL_KEYWORDS = [
    "education", "science", "mathematics", "computer science",
    "physics", "chemistry", "biology", "engineering", "machine learning",
    "artificial intelligence", "technology", "history", "economics", "geography", "medicine", "law", "philosophy", "psychology", "sociology", "literature", "language", "linguistics", "learning", "teaching", "research"
]

def get_wikipedia_summary(query):
    """
    Fetches a Wikipedia summary for a given query, ensuring the content is educational.
    
    Args:
        query (str): The topic to search for on Wikipedia.
    
    Returns:
        str: The summary of the most relevant Wikipedia page with an educational focus.
    """
    wiki = wikipediaapi.Wikipedia(user_agent="EducationalAggregator/1.0", language="en")

    try:
        # Fetch the best match for the query
        page = wiki.page(query)

        # Check if the page exists
        if not page.exists():
            return "No Wikipedia page found for this topic."

        # Get page categories
        categories = [cat.lower() for cat in page.categories.keys()]
        
        # Check if any category is related to education
        if any(keyword in cat for keyword in EDUCATIONAL_KEYWORDS for cat in categories):
            return page.summary[:500]  # Return first 500 characters of summary
        
        return "The topic exists but does not seem educational."

    except wikipedia.exceptions.DisambiguationError as e:
        # If multiple options exist, try to find an educational one
        for option in e.options:
            try:
                sub_page = wiki.page(option)
                sub_categories = [cat.lower() for cat in sub_page.categories.keys()]
                
                if any(keyword in cat for keyword in EDUCATIONAL_KEYWORDS for cat in sub_categories):
                    return sub_page.summary[:500]
            except:
                continue

        return "Multiple pages found, but none appear to be educational."

    except wikipedia.exceptions.PageError:
        return "No Wikipedia page found for this topic."