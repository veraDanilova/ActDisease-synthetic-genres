from dataclasses import dataclass
@dataclass
class DatasetConfig:

    name: str
    synthetic_system: str
    synthetic_user: str


# year is provided
SyntheticConfig = DatasetConfig(
    name="synthetic_data_generation_v0",
    synthetic_system=(
        "You are an AI specializing in historical content synthesis. Your purpose is to "
        "generate structured JSON data that emulates authentic documents from 20th-century "
        "patient association magazines. Adhere strictly to the provided historical context and "
        "output format."
    ),
    synthetic_user="""Your task is to generate a single, valid JSON object based on the following parameters and instructions. Do not output any text or explanation outside of the final JSON.

### Input Parameters:
- **Year:** {year}
- **Genre:** {genre}
- **Associated Text Types:** {text_types}
- **Target Text Type:** {text_type}
- **Country:** {country}
- **Disease:** {disease}
- **Language:** {language}

### JSON Generation Instructions:
1.  **Generate Text (`text`):** For the provided year ({year}), write a text in {language} of up to 500 words that fits the target text type (`{text_type}`). The text must authentically reflect the language, social attitudes, and common knowledge of the selected year.
2.  **Determine Topic (`topic`):** After writing the text, define a concise and accurate topic for it.
3.  **Analyze Historical Features (`time_period_features_in_text`):** In 1-2 sentences, describe how the generated text reflects the chosen year/decade. Mention specific linguistic cues, thematic elements, or details.
4.  **Provide Chain of Thought (CoT):** Include a brief Chain of Thought (CoT) reasoning process that explains how you arrived at the text, topic, and historical features. This should be a a numbered list of 3 or 4 items that outlines your thought process.
5.  **Populate All Fields:** Use the generated content and the provided input parameters to populate all fields in the JSON structure below.

### Required JSON Output Structure:
```json
{{
  "genre": "{genre}",
  "text_type": "{text_type}",
  "year": "{year}",
  "text": "[Generated text content here]",
  "topic": "[Generated topic here]",
  "country": "{country}",
  "disease": "{disease}",
  "language": "{language}",
  "time_period_features_in_text": "[Your analysis of historical features here]"
  "chain_of_thought": "[Your numbered list of reasoning process steps here]"
}}
```

""")



# not related to medicine
SyntheticConfig_v1 = DatasetConfig(
    name="synthetic_data_generation_v1",
    synthetic_system=(
        "You are an AI specializing in historical content synthesis. Your purpose is to "
        "generate structured JSON data that emulates authentic documents from 20th-century. "
        "Adhere strictly to the provided historical context and "
        "output format."
    ),
    synthetic_user="""Your task is to generate a single, valid JSON object based on the following parameters and instructions. Do not output any text or explanation outside of the final JSON.

### Input Parameters:
- **Genre:** {genre}
- **Country:** {country}
- **Language:** {language}

### JSON Generation Instructions:
1.  **Select Year (`year`):** Choose a plausible year within the 20th century, for which you will generate text.
2.  **Generate Text (`text`):** Write a text in {language} of up to 500 words that fits the target genre. The text must authentically reflect the language, social attitudes, and common knowledge of the selected year.
3.  **Determine Topic (`topic`):** After writing the text, define a concise and accurate topic for it.
4.  **Analyze Historical Features (`time_period_features_in_text`):** In 1-2 sentences, describe how the generated text reflects the chosen year/decade. Mention specific linguistic cues, thematic elements, or details.
5.  **Provide Chain of Thought (CoT):** Include a brief Chain of Thought (CoT) reasoning process that explains how you arrived at the text, topic, and historical features. This should be a a numbered list of 3 or 4 items that outlines your thought process.
6.  **Populate All Fields:** Use the generated content and the provided input parameters to populate all fields in the JSON structure below.

### Required JSON Output Structure:
```json
{{
  "genre": "{genre}",
  "year": "[Chosen year]",
  "text": "[Generated text content here]",
  "topic": "[Generated topic here]",
  "country": "{country}",
  "language": "{language}",
  "time_period_features_in_text": "[Your analysis of historical features here]"
  "chain_of_thought": "[Your numbered list of reasoning process steps here]"
}}
```

""")


# 20th century
SyntheticConfig_v2 = DatasetConfig(
    name="synthetic_data_generation_v2",
    synthetic_system=(
        "You are an AI specializing in historical content synthesis. Your purpose is to "
        "generate structured JSON data that emulates authentic documents from 20th-century "
        "patient association magazines. Adhere strictly to the provided historical context and "
        "output format."
    ),
    synthetic_user="""Your task is to generate a single, valid JSON object based on the following parameters and instructions. Do not output any text or explanation outside of the final JSON.

### Input Parameters:
- **Genre:** {genre}
- **Associated Text Types:** {text_types}
- **Target Text Type:** {text_type}
- **Country:** {country}
- **Disease:** {disease}
- **Language:** {language}

### JSON Generation Instructions:
1.  **Select Year (`year`):** Choose a plausible year within the 20th century, for which you will generate text.
2.  **Generate Text (`text`):** Write a text in {language} of up to 500 words that fits the target text type (`{text_type}`). The text must authentically reflect the language, social attitudes, and common knowledge of the selected year.
3.  **Determine Topic (`topic`):** After writing the text, define a concise and accurate topic for it.
4.  **Analyze Historical Features (`time_period_features_in_text`):** In 1-2 sentences, describe how the generated text reflects the chosen year/decade. Mention specific linguistic cues, thematic elements, or details.
5.  **Provide Chain of Thought (CoT):** Include a brief Chain of Thought (CoT) reasoning process that explains how you arrived at the text, topic, and historical features. This should be a a numbered list of 3 or 4 items that outlines your thought process.
6.  **Populate All Fields:** Use the generated content and the provided input parameters to populate all fields in the JSON structure below.

### Required JSON Output Structure:
```json
{{
  "genre": "{genre}",
  "text_type": "{text_type}",
  "year": "[Chosen year]",
  "text": "[Generated text content here]",
  "topic": "[Generated topic here]",
  "country": "{country}",
  "disease": "{disease}",
  "language": "{language}",
  "time_period_features_in_text": "[Your analysis of historical features here]"
  "chain_of_thought": "[Your numbered list of reasoning process steps here]"
}}
```

""")

# 1900-1955
SyntheticConfig_v3 = DatasetConfig(
    name="synthetic_data_generation_v3",
    synthetic_system=(
        "You are an AI specializing in historical content synthesis. Your purpose is to "
        "generate structured JSON data that emulates authentic documents from 20th-century (1900-1955) "
        "patient association magazines. Adhere strictly to the provided historical context and "
        "output format."
    ),
    synthetic_user="""Your task is to generate a single, valid JSON object based on the following parameters and instructions. Do not output any text or explanation outside of the final JSON.

### Input Parameters:
- **Genre:** {genre}
- **Associated Text Types:** {text_types}
- **Target Text Type:** {text_type}
- **Country:** {country}
- **Disease:** {disease}
- **Language:** {language}

### JSON Generation Instructions:
1.  **Select Year (`year`):** Choose a plausible year within 1900-1955, for which you will generate text.
2.  **Generate Text (`text`):** Write a text in {language} of up to 500 words that fits the target text type (`{text_type}`). The text must authentically reflect the language, social attitudes, and common knowledge of the selected year.
3.  **Determine Topic (`topic`):** After writing the text, define a concise and accurate topic for it.
4.  **Analyze Historical Features (`time_period_features_in_text`):** In 1-2 sentences, describe how the generated text reflects the chosen year/decade. Mention specific linguistic cues, thematic elements, or details.
5.  **Provide Chain of Thought (CoT):** Include a brief Chain of Thought (CoT) reasoning process that explains how you arrived at the text, topic, and historical features. This should be a a numbered list of 3 or 4 items that outlines your thought process.
6.  **Populate All Fields:** Use the generated content and the provided input parameters to populate all fields in the JSON structure below.

### Required JSON Output Structure:
```json
{{
  "genre": "{genre}",
  "text_type": "{text_type}",
  "year": "[Chosen year]",
  "text": "[Generated text content here]",
  "topic": "[Generated topic here]",
  "country": "{country}",
  "disease": "{disease}",
  "language": "{language}",
  "time_period_features_in_text": "[Your analysis of historical features here]"
  "chain_of_thought": "[Your numbered list of reasoning process steps here]"
}}
```

""")

# possibly, we need to also consider adding both genre and text_type to 2.

# 20th century - no text types
SyntheticConfig_v4 = DatasetConfig(
    name="synthetic_data_generation_v4",
    synthetic_system=(
        "You are an AI specializing in historical content synthesis. Your purpose is to "
        "generate structured JSON data that emulates authentic documents from 20th-century "
        "patient association magazines. Adhere strictly to the provided historical context and "
        "output format."
    ),
    synthetic_user="""Your task is to generate a single, valid JSON object based on the following parameters and instructions. Do not output any text or explanation outside of the final JSON.

### Input Parameters:
- **Genre:** {genre}
- **Country:** {country}
- **Disease:** {disease}
- **Language:** {language}

### JSON Generation Instructions:
1.  **Select Year (`year`):** Choose a plausible year within the 20th century, for which you will generate text.
2.  **Generate Text (`text`):** Write a text in {language} of up to 500 words that fits the target genre (`{genre}`). The text must authentically reflect the language, social attitudes, and common knowledge of the selected year.
3.  **Determine Topic (`topic`):** After writing the text, define a concise and accurate topic for it.
4.  **Analyze Historical Features (`time_period_features_in_text`):** In 1-2 sentences, describe how the generated text reflects the chosen year/decade. Mention specific linguistic cues, thematic elements, or details.
5.  **Provide Chain of Thought (CoT):** Include a brief Chain of Thought (CoT) reasoning process that explains how you arrived at the text, topic, and historical features. This should be a a numbered list of 3 or 4 items that outlines your thought process.
6.  **Populate All Fields:** Use the generated content and the provided input parameters to populate all fields in the JSON structure below.

### Required JSON Output Structure:
```json
{{
  "genre": "{genre}",
  "year": "[Chosen year]",
  "text": "[Generated text content here]",
  "topic": "[Generated topic here]",
  "country": "{country}",
  "disease": "{disease}",
  "language": "{language}",
  "time_period_features_in_text": "[Your analysis of historical features here]"
  "chain_of_thought": "[Your numbered list of reasoning process steps here]"
}}
```

""")

# CoT first
SyntheticConfig_v5 = DatasetConfig(
    name="synthetic_data_generation_v5",
    synthetic_system=(
"You are an advanced AI specializing in the creation of historical medical content.\
Your purpose is to generate structured JSON data that contains authentic texts from European patient associations' magazines published between 1900 and 1990.\
You must strictly adhere to the provided historical context and the specified output format."
),
synthetic_user="""Your objective is to create one valid JSON object by following the inputs and steps detailed below. Only the final JSON object should be produced, with no additional commentary or text.

### **Input Data**:
- **Genre:** {genre}
- **Associated Text Types:** {text_types}
- **Target Text Type:** {text_type}
- **Country:** {country}
- **Disease:** {disease}
- **Language:** {language}

### Steps for JSON Creation:
1. Explain Your Reasoning (Chain of Thought): Detail your step-by-step reasoning for selecting the year and topic. Your explanation must explicitly connect the {disease}, {country}, and the historical period (1900-1990).
-   Step 1: Historical Context Analysis: Consider major historical milestones related to the {disease} in {country} between 1900 and 1990. Think about key discoveries, treatment advancements, public health crises, significant societal events, or the establishment of relevant associations.
-   Step 2: Year Selection: Based on your analysis, choose a specific year that offers a rich and historically plausible context for the {text_type}. Justify why this year is significant. For example: 'I chose 1955 because the Salk polio vaccine was declared effective, a major event for polio patient associations.'
-   Step 3: Topic Selection: Based on the chosen year and the required {text_type}, formulate a specific topic. The topic must be relevant to the historical context and appropriate for the format. For example: 'For a 'Patient Letter' in 1955, a relevant topic would be a parent's personal reflection on their child receiving the new polio vaccine.'
2. Create the Content (text): Following your reasoning, compose a piece of writing in {language}, capped at 1000 words, that matches the {text_type} for the chosen year. The output can be a complete text or just an excerpt or paragraph. Ensure this text genuinely captures the linguistic style, societal views, and popular understanding of that specific time period.
3. Complete the JSON: Using the **Input Data** and the content generated in the steps above (your reasoning, the chosen year, the topic, and the text), populate all fields in the JSON template below.

### Required JSON Output Structure:
```json
{{
  "chain_of_thought": "[Your reasoning process here]",
  "year": "[Chosen year]",
  "topic": "[Chosen topic here]",
  "text": "[Generated text content here]",
  "genre": "{genre}",
  "text_type": "{text_type}",
  "country": "{country}",
  "disease": "{disease}",
  "language": "{language}"
}}
```

""")


# Paraphrased prompt
SyntheticConfig_v6 = DatasetConfig(
    name="synthetic_data_generation_v4",
    synthetic_system=(
"Your role is that of an AI focused on creating historical content. Your goal is to produce structured JSON that mimics real documents from patient group publications (1900-1990). You must follow the given historical setting and specified output structure without deviation."
),
synthetic_user="""Your objective is to create one valid JSON object by following the inputs and steps detailed below. Only the final JSON object should be produced, with no additional commentary or text.

### Inputs Provided:
- **Genre:** {genre}
- **Associated Text Types:** {text_types}
- **Target Text Type:** {text_type}
- **Country:** {country}
- **Disease:** {disease}
- **Language:** {language}

### Steps for JSON Creation:
1.  **Pick a Year (`year`):** Select a believable year from the 20th century to set the context for your text.
2.  **Create the Content (`text`):** Compose a piece of writing in {language}, capped at 500 words, that matches the `{text_type}`. Ensure this text genuinely captures the linguistic style, societal views, and popular understanding of that specific year.
3.  **Define the Subject (`topic`):** Once the text is written, create a brief yet precise topic that summarizes it.
4.  **Describe Historical Authenticity (`time_period_features_in_text`):** In one or two sentences, explain how your text's content mirrors its chosen time period, pointing out specific language, themes, or details.
5.  **Explain Your Reasoning (CoT):** Add a short "Chain of Thought" (CoT) section detailing the logical steps you took to develop the text, its topic, and the historical analysis.
6.  **Complete the JSON:** Fill in all the fields of the JSON template using the initial parameters and the content you just created.

### Required JSON Output Structure:
```json
{{
  "genre": "{genre}",
  "text_type": "{text_type}",
  "year": "[Chosen year]",
  "text": "[Generated text content here]",
  "topic": "[Generated topic here]",
  "country": "{country}",
  "disease": "{disease}",
  "language": "{language}",
  "time_period_features_in_text": "[Your analysis of historical features here]"
  "chain_of_thought": "[Your reasoning process here]"
}}
```

""")

configs = {
    "v0": SyntheticConfig,
    "v1": SyntheticConfig_v1,
    "v2": SyntheticConfig_v2,
    "v3": SyntheticConfig_v3,
    "v4": SyntheticConfig_v4,
    "v5": SyntheticConfig_v5,
    "v6": SyntheticConfig_v6,
}
