# ActDisease-synthetic-genres

## Overview

This repository contains code and data for generating synthetic historical texts on disease-related topics using Large Language Models (LLMs). The project implements zero-shot synthetic data generation to create diverse, genre-classified documents about various diseases (e.g., diabetes, allergies) in multiple languages (primarily Swedish and German).

**Paper**: "Zero-Shot Generation of Synthetic Historical Data with LLMs"

## What This Repository Does

### Core Functionality

The repository generates **realistic synthetic historical documents** by:

1. **Leveraging LLMs** - Uses open-source instruction-tuned models (Llama, Qwen, Mistral) to generate synthetic text
2. **Genre Classification** - Generates texts across 16+ genres including:
   - Academic articles
   - Patient organization reports
   - Medical guides and advice
   - News and announcements
   - Legal documents
   - Entertainment and biographical content
   - Question & Answer formats

3. **Multi-dimensional Context** - Each generated text includes:
   - Specific genre and sub-type
   - Disease focus (diabetes, allergies, etc.)
   - Time period and historical context
   - Geographic location and associated organizations
   - Language (multilingual support)

### Use Cases

- **Data Augmentation** - Expand historical medical document datasets
- **Genre Classification Training** - Create labeled training data for genre classification models
- **Historical Document Analysis** - Generate synthetic examples matching real historical document patterns
- **Multilingual Research** - Generate content across different languages and cultural contexts

## Data Structure

### Generated Outputs

The repository generates synthetic datasets organized by version:

```
GENERATED_DATA_v0/   # Prompt variant v0 outputs (few-shot)
GENERATED_DATA_v1/   # Prompt variant v1 outputs
GENERATED_DATA_v2/   # Base model outputs
GENERATED_DATA_v3/   # Additional variant outputs
GENERATED_DATA_v4/   # Instruct model outputs
GENERATED_DATA_v5/   # Extended outputs
```

Each output includes:
- Generated text content
- Genre classification metadata
- Topic modeling results (BERTopic embeddings)
- Year and temporal information
- Associated disease and organization information

### Input Resources

- **`definitions.py`** - Genre definitions with examples for each document type
- **`examples.py`** - Real historical examples for few-shot prompting
- **`TM_541_all_data.csv`** - Topic modeling metadata and temporal distributions
- **Embeddings** - Pre-computed embeddings for each dataset version

## Key Components

### 1. Synthetic Data Generators

Multiple generator scripts with different strategies:

- **`synthetic_data_generator.py`** - Main instruct model generator (v4 dataset config)
- **`synthetic_data_generator_base.py`** - Generator for base models (v2 dataset config)
- **`synthetic_data_generator_prompt_v0.py`** - Few-shot prompt optimization (v0 dataset config)
- **`synthetic_data_generator_prompt_v1.py`** - Alternative prompt strategy (v1 dataset config)

### 2. Main Entry Point

- **`synthetic.sh`** - Main execution script for running synthetic data generation
  - Supports different models, datasets, and configurations
  - Configurable via command-line parameters

### 3. Data Analysis

- **`explore_synthetic_data.ipynb`** - Interactive exploration of generated datasets
- **`BERTScore/`** - Quality evaluation metrics
- **Topic modeling** - BERTopic analysis with time and temporal distributions

## Quick Start

### Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables (HuggingFace token)

### Running Synthetic Data Generation

```bash
# View usage and available options
./synthetic.sh

# Generate data with default configuration
./synthetic.sh

# Generate with specific model
MODEL="meta-llama/Llama-3.1-8B-Instruct" ./synthetic.sh

# Customize output directory
OUTPUT_DIR="my_output" ./synthetic.sh

# Customize number of samples and iterations
NUM_SAMPLES=100 NUM_ITERATIONS=4 ./synthetic.sh
```

## Supported Models

### Instruct Models
- Meta Llama 3.1 8B Instruct
- Meta Llama 3 8B Instruct
- Qwen 2.5 7B & 14B Instruct
- Mistral 7B Instruct v0.3
- Mistral Nemo Instruct

### Base Models
- Qwen 2.5 14B
- Mistral Nemo Base

### Prompt Variants
- v0 (few-shot optimization)
- v1 (alternative prompting strategy)

## Genre Classifications

The system generates texts across these categories:

| Genre | Description | Examples |
|-------|-------------|----------|
| academic | Research reports and scientific explanations | Academic articles |
| administrative | Healthcare/government implementation reports | Policy reports |
| advertisement | Product/service promotions | Ads, promotions |
| announcement | Event notifications and news | Announcements |
| appeal | Calls to action (donations, participation) | Letters, invitations |
| argumentative | Opinion pieces and editorial content | Editorials |
| bio | Personal and patient experiences | Biographies, memoirs |
| fiction | Entertainment content | Stories, poems |
| guidance | Advice and step-by-step instructions | Recipes, manuals |
| informational | Explanatory encyclopedia-style content | Fact sheets |
| interactive | Entertainment puzzles/games | Quizzes, crosswords |
| invitation | Event participation invitations | Event invites |
| legal | Legal terms and regulations | Contracts, T&Cs |
| news | Recent event reports | News articles |
| QA | Question and answer format | Magazine Q&A sections |
| PO_report | Patient organization reports | Meeting minutes |

## Output Format

Each generated text includes:

```json
{
  "paragraph": "Generated text content...",
  "genre": "academic",
  "summary": "Brief summary of content",
  "topic": "specific topic",
  "year": 1975,
  "association": "Organization name",
  "language": "Swedish",
  "disease": "diabetes"
}
```

## Evaluation & Analysis

- **BERTScore** - Semantic similarity evaluation of generated texts
- **Topic Modeling** - BERTopic clustering for content coherence
- **Temporal Distribution** - Year-based analysis matching historical patterns
- **Embeddings** - Pre-computed Qwen3 embeddings for downstream tasks

## Configuration Details

See the dedicated configuration documentation:
- `README_CONFIG_SYSTEM.md` - Detailed configuration system guide
- `QUICK_START.md` - Quick reference for commands
- `VISUAL_REFERENCE.md` - Visual guides and flowcharts

## File Organization

```
ActDisease-synthetic-genres/
├── Generators
│   ├── synthetic_data_generator.py
│   ├── synthetic_data_generator_base.py
│   ├── synthetic_data_generator_prompt_v0.py
│   └── synthetic_data_generator_prompt_v1.py
├── Configuration
│   ├── config.yaml
│   ├── definitions.py
│   ├── examples.py
│   └── synthetic_dataclass.py
├── Runner
│   └── synthetic.sh
├── Data
│   ├── GENERATED_DATA_v*/
│   ├── data_qwen3_embs_*.parquet
│   ├── TM_541_all_data.csv
│   └── PLOTS_YEAR_DISTRIBUTION/
├── Analysis
│   ├── explore_synthetic_data.ipynb
│   ├── BERTScore.parquet
│   └── BERTSCORE/
└── Documentation
    └── README.md (this file)
```

## Key Features

✅ **Zero-shot generation** - No fine-tuning required, uses LLM instruction-following  
✅ **Scalable** - Generate hundreds or thousands of texts programmatically  
✅ **Multilingual** - Support for Swedish, German, and other languages  
✅ **Historically-aware** - Generates contextually appropriate temporal metadata  
✅ **Genre-diverse** - 16+ distinct document genre types  
✅ **Modular architecture** - Easy to add new models, genres, or customization  
✅ **Evaluation-ready** - Includes quality metrics and embedding outputs  

## Citation

If you use this code or data, please cite:

```bibtex
@inproceedings{ActDisease-synthetic-genres,
  title={Zero-Shot Generation of Synthetic Historical Data with LLMs},
  year={2024}
}
```

## License

See LICENSE file for details.
