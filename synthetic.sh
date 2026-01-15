#!/bin/bash

# Number of synthetic samples to generate
NUM_SAMPLES=100 # prompt versions except v0 - number of samples per language in a run
# NUM_SAMPLES=2 # prompt v0 - number of samples per year

###################################
# select model and output directory
###################################

# -- LLaMA -- 

# MODEL="meta-llama/Llama-3.1-8B-Instruct"
# OUT_DIR="SYNTH_LLAMA-3.1-8B-Instruct"

# MODEL="meta-llama/Meta-Llama-3-8B-Instruct"
# OUT_DIR="SYNTH_LLAMA-3-8B-Instruct"

# -- Qwen --

MODEL="Qwen/Qwen2.5-7B-Instruct"
OUT_DIR="SYNTH_QWEN-2.5-7b-Instruct"

# MODEL="Qwen/Qwen2.5-14B-Instruct"
# OUT_DIR="SYNTH_QWEN-2.5-14B-Instruct"

# MODEL="Qwen/Qwen2.5-14B"
# OUT_DIR="SYNTH_QWEN-2.5-14B"

# -- Mistral --

# MODEL="mistralai/Mistral-Nemo-Base-2407"
# OUT_DIR="SYNTH_MISTRAL-Nemo-Base-2407"

# MODEL="mistralai/Mistral-Nemo-Instruct-2407"
# OUT_DIR="SYNTH_MISTRAL-Nemo-Instruct-2407"

##########################
# Generation options
##########################

# -- Instruct models --
for i in `seq 1 4`; do
    python synthetic_data_generator.py \
        --output_dir $OUT_DIR \
        --num_samples $NUM_SAMPLES \
        --model $MODEL \
        --dataset_config_name "v4" 
done

## -- Base models --
# for i in `seq 1 2`; do
#     python synthetic_data_generator_base.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v2" 
# done

## -- Prompt v1 -- 
# for i in `seq 1 2`; do
#     python synthetic_data_generator_prompt_v1.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v1" 
# done

## -- Prompt v0 -- 
# for i in `seq 1 2`; do
#     python synthetic_data_generator_prompt_v0.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v0" 
# done

## -- Other prompt versions -- 
# python synthetic_data_generator.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v2" 