# LLM Content Process

A Python-based content analysis and generation tool that processes responses from multiple Large Language Models (LLMs), analyzes keyword usage and themes, and generates optimized content drafts.

## Overview

This project analyzes LLM-generated content from different AI models (ChatGPT, Gemini, AIMode) to identify patterns, themes, and keyword usage. It then aggregates these insights to generate an SEO-optimized content draft focused on rental properties in Koramangala, Bengaluru.

## Project Structure

```
llm_content_process/
├── data/                      # Input data folder
│   ├── aimode.txt            # AIMode LLM response
│   ├── chatgpt.txt           # ChatGPT LLM response
│   └── gemini.txt            # Gemini LLM response
├── output/                    # Generated output files
│   ├── analysis.json         # Detailed analysis results
│   ├── summary.txt           # Aggregated patterns summary
│   └── final_draft.txt       # Generated optimized content
└── src/                       # Source code
    ├── main.py               # Main orchestration script
    ├── loader.py             # Data loading module
    ├── analyzer.py           # Content analysis module
    ├── aggregator.py         # Pattern aggregation module
    └── draft_generator.py    # Final draft generation module
```

## Features

### 1. **Multi-Source LLM Analysis**
   - Loads and processes responses from multiple LLM providers
   - Supports ChatGPT, Gemini, and AIMode responses

### 2. **Keyword Analysis**
   - Tracks keyword frequency and positioning
   - Identifies primary keywords based on usage patterns
   - Calculates average keyword positions across responses

### 3. **Theme Extraction**
   - Identifies content themes across responses:
     - Pricing trends
     - Amenities and facilities
     - Location information
     - Connectivity details
     - Property types

### 4. **Pattern Aggregation**
   - Combines analysis from multiple sources
   - Identifies common themes and patterns
   - Ranks keywords by frequency and position

### 5. **Content Generation**
   - Generates SEO-optimized content drafts
   - Strategically places keywords
   - Structures content with relevant sections
   - Creates comprehensive guides based on aggregated data

## Installation

### Prerequisites
- Python 3.7 or higher

### Setup
1. Clone or extract the project files
2. Navigate to the project directory:
   ```bash
   cd llm_content_process
   ```

3. No external dependencies required (uses Python standard library)

## Usage

### Running the Full Pipeline

```bash
cd src
python main.py
```

This will:
1. Load LLM responses from the `data/` folder
2. Analyze each response for keywords and themes
3. Aggregate patterns across all responses
4. Generate an optimized content draft
5. Save all outputs to the `output/` folder

### Running Individual Modules

Each module can be tested independently:

```bash
# Test data loader
python loader.py

# Test analyzer
python analyzer.py

# Test aggregator
python aggregator.py

# Test draft generator
python draft_generator.py
```

## Input Format

Place text files in the `data/` folder with the following names:
- `chatgpt.txt` - ChatGPT response
- `gemini.txt` - Gemini response
- `aimode.txt` - AIMode response

Each file should contain the complete LLM response text.

## Output Files

### 1. `analysis.json`
Detailed analysis of each LLM response including:
- Keyword counts and positions
- Identified themes
- Structured data for each model

### 2. `summary.txt`
Aggregated patterns including:
- Most common themes across all responses
- Keyword frequency totals
- Average keyword positions

### 3. `final_draft.txt`
SEO-optimized content draft with:
- Strategic keyword placement
- Structured sections (pricing, amenities, connectivity)
- Comprehensive guide format

## Customization

### Adding New Keywords

Edit `analyzer.py` to add custom keywords:

```python
KEYWORDS = [
    "rent in koramangala",
    "flats for rent in koramangala",
    "apartment for rent in koramangala",
    # Add your keywords here
]
```

### Adding New Themes

Modify the `THEME_KEYWORDS` dictionary in `analyzer.py`:

```python
THEME_KEYWORDS = {
    "pricing": ["price", "rent", "cost", "budget", "₹"],
    "amenities": ["parking", "gym", "lift", "security", "power backup"],
    # Add your theme and keywords here
}
```

### Customizing Output Format

Modify the `generate_draft()` function in `draft_generator.py` to change the output structure and content format.

## Use Cases

- **SEO Content Optimization**: Generate keyword-optimized content from multiple AI sources
- **Multi-LLM Comparison**: Analyze how different LLMs approach the same topic
- **Content Research**: Identify common themes and patterns across AI-generated content
- **Real Estate Marketing**: Create comprehensive rental property guides
- **Keyword Research**: Discover keyword usage patterns and positioning strategies

## Technical Details

### Keyword Analysis Algorithm
1. Counts exact keyword occurrences (case-insensitive)
2. Tracks first position of each keyword in text
3. Calculates average position across all sources

### Theme Extraction Logic
- Uses predefined keyword mappings for theme categories
- Identifies presence of theme-related words in text
- Aggregates theme frequency across all responses

### Draft Generation Strategy
- Prioritizes keywords by average position
- Structures content with thematic sections
- Ensures natural keyword integration
- Creates comprehensive, SEO-friendly guides

## Contributing

To extend this project:
1. Add new LLM sources in `loader.py`
2. Implement additional analysis metrics in `analyzer.py`
3. Create new aggregation methods in `aggregator.py`
4. Develop alternative draft formats in `draft_generator.py`
