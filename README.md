# Codebase Analyzer with LLM

## Overview
I have developed a tool for codebase analysis using LLM which extracts structures insights from source code. 

## Solution Architecture

### Pipeline Design

Linear processing pipeline with five components:

1. **repo_loader.py** - Source normalization
   - Clones GitHub repos to temp directories
   - Validates local filesystem paths
   - Provides unified interface for both source types

2. **loader.py** - File discovery and reading
   - Recursive directory traversal
   - Extension-based filtering
   - UTF-8 reading with error tolerance

3. **splitter.py** - Document chunking
   - Splits large codebases into LLM-compatible chunks
   - Maintains overlap for context preservation
   - Uses LangChain RecursiveCharacterTextSplitter

4. **extractor.py** - LLM analysis engine
   - Interfaces with Hugging Face API
   - Constructs analysis prompts
   - Parses JSON responses with fallback

5. **app.py** - Orchestration layer
   - Coordinates pipeline execution
   - Handles output generation
   - Provides CLI interface


### Data Flow

```
GitHub URL / Local Path
        ↓
    Normalize
        ↓
   Load Files
        ↓
   Chunk Text
        ↓
  LLM Analysis
        ↓
  JSON Output
```

## Approach and Methodology

### Processing Strategy

- Source normalization for consistent handling regardless of origin
- Selective file loading based on programming language extensions
- Text splitting that prefers natural boundaries (newlines, spaces) to keep code intact
- Sequential chunk processing with LLM analysis
- Structured output aggregation

### LLM Integration

**Model Selection: Mistral-7B-Instruct-v0.2**
- Balanced code understanding and inference speed
- Accessible through Hugging Face API
- Good instruction-following capabilities

**Prompt Engineering**
- Clear role definition as senior software engineer
- Explicit JSON schema in prompt
- Structured output requirements
- Minimizes parsing complexity

**Token Management**
- Configurable chunk size (500 chars default)
- Overlap between chunks (50 chars) for context continuity
- Max response tokens: 512
- Prevents context window overflow

### Error Handling

- Graceful encoding failures using error-tolerant file reading
- Multiple JSON extraction strategies for malformed responses
- JSON5 parser for lenient parsing
- Empty dict returns instead of crashes

## Best Practices

### Code Quality
- Modular design with single responsibility per component
- Type hints for clarity
- Centralized configuration management
- Readable naming conventions

### Security
- API tokens in environment variables
- No credentials in version control
- Input validation before processing
- Isolated temp directories for cloned repos

## Setup and Installation

### Prerequisites
- Python 3.10+
- Git
- Hugging Face API token

### Installation
```bash
python -m venv my_env
my_env\Scripts\activate  # Windows
source my_env/bin/activate  # Unix/MacOS

# Install dependencies
pip install -r requirements.txt

# Create .env file with:
HUGGINGFACEHUB_API_TOKEN=your_token_here
```

### Dependencies
- langchain - LLM framework
- langchain-huggingface - Hugging Face integration
- langchain-text-splitters - Text chunking
- huggingface_hub - API client
- python-dotenv - Environment management
- json5 - Lenient JSON parsing

## Usage

```bash
# GitHub repository
python src/app.py --source https://github.com/codejsha/spring-rest-sakila --output outputs/knowledge.json

# Local directory
python src/app.py --source /path/to/project --output outputs/analysis.json
```

### Configuration
Edit `src/config.py` to customize:
- LLM_REPO_ID - Change model
- MAX_NEW_TOKENS - Response length (default: 512)
- CHUNK_SIZE - Chunk size (default: 500)
- CHUNK_OVERLAP - Context overlap (default: 50)
- SUPPORTED_EXTENSIONS - File types to analyze

## Output Format

JSON array with analysis per chunk:

```json
[
  {
    "high_level_overview": "Purpose and functionality",
    "components": [
      {
        "name": "ClassName or functionName",
        "signature": "Method/class signature",
        "description": "Functionality explanation"
      }
    ],
    "complexity_notes": "Complexity observations and risks"
  }
]
```

### Supported Languages
Java, Python, JavaScript, TypeScript, Go, C#, C++, Ruby, PHP, Scala, Kotlin, Rust, YAML

Add more in `config.py` SUPPORTED_EXTENSIONS

---