import pandas as pd
from transformers import AutoTokenizer
from huggingface_hub import InferenceClient
import tqdm
from typing import List, Optional

from transformers import (pipeline,
                          BitsAndBytesConfig)
import torch
from datasets import Dataset

import pandas as pd
from definitions import *
from synthetic_dataclass import *

from datetime import datetime

import os
import random 

import json, re

import dotenv
dotenv.load_dotenv()

import logging
logging.basicConfig(format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
                    datefmt='%m/%d/%Y %H:%M:%S',
                    level=logging.INFO)
logger = logging.getLogger(__name__)

from huggingface_hub import login
login(token=os.getenv("HUGGINGFACE_TOKEN"))
logger.info("Logged in to Hugging Face Hub.")
now = datetime.now().strftime("%Y-%m-%d_%H:%M")

from argparse import ArgumentParser


class SyntheticDSGenerator:

    def __init__(self, model_name: str, num_samples: int, output_dir: str):
        self.model_name = model_name
        self.num_samples = num_samples
        self.output_dir = output_dir
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.tokenizer.padding_side = "left"
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        # self.hfclient = InferenceClient(model=model_name,
        #                                 provider="fireworks-ai",
        #                                 token=os.getenv("HUGGINGFACE_TOKEN"))
        quantization_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=torch.bfloat16
        )

        self.hfclient = pipeline(
            "text-generation",
            model=self.model_name,
            tokenizer=self.tokenizer,
            model_kwargs={
                "quantization_config": quantization_config,
                "torch_dtype": torch.bfloat16,
                "device_map": "auto",
            }
            )

    def format_prompt_for_inference(self, system_prompt: str, user_prompt: str, **kwargs) -> str:

        template = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt.format(**kwargs)}
            ]

        return self.tokenizer.apply_chat_template(template, 
                                            tokenize=False, 
                                            add_generation_prompt=True)
    

    def generate_synthetic_data(self, genre: str,
                                text_types: List[str], 
                                text_type: str, 
                                country: str, 
                                disease: str, 
                                language: str, 
                                seed: int) -> str:   
        torch.manual_seed(seed)
        random.seed(seed)

        SyntConfig = configs.get(args.dataset_config_name)

        template = self.format_prompt_for_inference(
            system_prompt=SyntConfig.synthetic_system,
            user_prompt=SyntConfig.synthetic_user,
            genre=genre,
            text_types=text_types,
            text_type=text_type,
            country=country,
            disease=disease,
            language=language
        )

        # self.hfclient.text_generation(template, 
        #                             do_sample=True, 
        #                             max_new_tokens=2048,
        #                             temperature=0.8,
        #                             top_p=0.95,
        #                             seed=seed)
        return self.hfclient(template, 
                        do_sample=True, 
                        max_new_tokens=2048,
                        temperature=0.8,
                        top_p=0.95,
                        return_full_text=False,
                        )

    def save_data(self, df: pd.DataFrame):

        file_path = os.path.join(self.output_dir, f"synthetic_data_{now}.csv")
        df.to_csv(file_path)
        logger.info(f"Data saved to {file_path}")

def sample_arguments(genres: List[str], diseases: List[str], **kwargs) -> Optional[dict]:
      
    genre = random.choice(list(genres))
    text_type = random.choice(genre_text_types[genre])
    disease = random.choice(diseases)
    seed = random.randint(0, 10000)
    return {
        "genre": genre,
        "text_types": genre_text_types[genre],
        "text_type": text_type,
        "country": kwargs.get("country", "Sweden"),
        "disease": disease,
        "language": kwargs.get("language", "Swedish"),
        "seed": seed
    }

def clean_and_parse_json_response(response_text: str) -> dict:

    if "```json" in response_text:
        clean_response = response_text.split("```json")[1].strip()
    else:
        clean_response = response_text
    
    # The model might still output the closing ```, remove it
    if clean_response.endswith("```"):
        clean_response = clean_response[:-3].strip()

    try:
        out = json.loads(re.sub('\n', '', clean_response))
    except json.JSONDecodeError as e:
        logger.error(f"JSON decoding error: {e}")
        logger.error(f"Response text: {clean_response}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error during JSON parsing: {e}")
        logger.error(f"Response text: {clean_response}")
        return None
    if not isinstance(out, dict):
        logger.error(f"Expected a dictionary but got: {type(out)}")
        return None
    
    return out


def main(args):

    generator = SyntheticDSGenerator(model_name=args.model, 
                                        num_samples=args.num_samples, 
                                        output_dir=args.output_dir)
    


    languages = ["Swedish", "German", "French", "English"]
    countries = ["Sweden", "Germany", "France", "United Kingdom"]

    genres = genre_text_types.keys()
    
    diseases = ["asthma", 
                "diabetes", 
                "allergy", 
                "multiple sclerosis", 
                "rheumatism", 
                "arthritis", 
                "polio",
                "heart disease",
                "lung disease",
                "tuberculosis",
                "paralysis"]
    
    # parsed_dataset = []

    
    # for language, country in zip(languages, countries):
    #     for i in tqdm.tqdm(range(args.num_samples), desc="Generating synthetic data"):
              
    #         sample_args = sample_arguments(genres, diseases, country=country, language=language)
    #         if sample_args is None:
    #             logger.warning("No valid sample arguments generated. Skipping iteration.")
    #             continue
    #         data = generator.generate_synthetic_data(
    #             **sample_args
    #         )
    #         data = data[0]['generated_text'] if isinstance(data, list) else data['generated_text']
    #         if data is None:
    #             logger.warning("No data generated. Skipping iteration.")
    #             continue
    #         parsed_data = clean_and_parse_json_response(data)
    #         if parsed_data is None:
    #             logger.warning("Failed to parse JSON response. Skipping iteration.")
    #             continue
    #         parsed_dataset+=[parsed_data]

    #         if (i + 1) % 15 == 0 and parsed_dataset:
    #             logger.info(f"Checkpoint at iteration {i + 1}. Saving {len(parsed_dataset)} records...")
                
    #             checkpoint_df = pd.DataFrame.from_records(parsed_dataset)
    #             generator.save_data(checkpoint_df)

    # generator.save_data(pd.DataFrame.from_records(parsed_dataset))
    logger.info("Preparing all prompts for batch processing...")
    all_prompts = []
    total_samples = args.num_samples * len(languages)
        
    with tqdm.tqdm(total=total_samples, desc="Preparing prompts") as pbar:
        for language, country in zip(languages, countries):
            for i in range(args.num_samples):
                sample_args = sample_arguments(genres, diseases, country=country, language=language)
                if sample_args is None:
                    pbar.update(1)
                    continue

                SyntConfig = configs.get(args.dataset_config_name)
                prompt = generator.format_prompt_for_inference(
                    system_prompt=SyntConfig.synthetic_system,
                    user_prompt=SyntConfig.synthetic_user,
                    **sample_args
                    )
                all_prompts.append(prompt)
                pbar.update(1)

    logger.info(f"Total prompts prepared: {len(all_prompts)}")

    prompt_dataset = Dataset.from_dict({"prompt": all_prompts})

    logger.info("Starting batch inference on the GPU...")
    generated_outputs = generator.hfclient(
        prompt_dataset['prompt'],
        batch_size=8, 
        do_sample=True, 
        max_new_tokens=2048,
        temperature=0.8,
        top_p=0.95,
        return_full_text=False
    )
    logger.info("Batch inference completed.")

    logger.info("Parsing all generated responses...")
    parsed_dataset = []
    for output in tqdm.tqdm(generated_outputs, desc="Parsing responses"):
        
        if not output:
            continue
            
        generated_text = output[0]['generated_text']
        parsed_data = clean_and_parse_json_response(generated_text)
        
        if parsed_data is None:
            logger.warning("Failed to parse a JSON response. Skipping.")
            continue
        
        parsed_dataset.append(parsed_data)

    logger.info("Final save. Saving all collected data...")
    if parsed_dataset:
        final_df = pd.DataFrame.from_records(parsed_dataset)
        generator.save_data(final_df)
    else:
        logger.warning("No valid data was generated in the end.")
                

if __name__ == "__main__":
    # Set up argument parser
    # This parser is used to generate synthetic data for the ActDisease genre classifier.
    # It allows users to specify the output directory, number of samples, and model to use.
    # The generated data will be in four languages: Swedish, German, French, and English.

    parser = ArgumentParser(
        description="Generate synthetic data for the ActDisease genre classifier in four languages: Swedish, German, French, and English.")

    parser.add_argument(
        "--output_dir",
        type=str,
        default="synthetic_data",
        help="Directory to save the generated synthetic data."
    )
    parser.add_argument(
        "--num_samples",
        type=int,
        default=1000,
        help="Number of synthetic samples per language to generate."
    )
    parser.add_argument(
        "--model",
        type=str,
        default="meta-llama/Llama-3.1-8B-Instruct",  # or any other model you prefer
        help="Model to use for generating synthetic data."
        )
    
    parser.add_argument("--dataset_config_name", type=str, required=True, help="Name of the dataset config to use.")

    args = parser.parse_args()

    args.output_dir = os.path.join(os.getenv('LOCAL_DIR'), args.output_dir)
    os.makedirs(args.output_dir, exist_ok=True)

    main(args)

