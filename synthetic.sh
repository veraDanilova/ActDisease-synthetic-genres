MODEL="meta-llama/Llama-3.1-8B-Instruct"
OUT_DIR="SYNTH_LLAMA-3.1-8B-Instruct"

# mistralai/Mistral-7B-Instruct-v0.3

# MODEL="meta-llama/Meta-Llama-3-8B-Instruct"
# OUT_DIR="SYNTH_LLAMA-3-8B-Instruct"

NUM_SAMPLES=2

# MODEL="Qwen/Qwen2.5-7B-Instruct"
# OUT_DIR="SYNTH_QWEN-2.5-7b-Instruct"

# MODEL="Qwen/Qwen2.5-14B-Instruct"
# OUT_DIR="SYNTH_QWEN-2.5-14B-Instruct"

# MODEL="Qwen/Qwen2.5-14B"
# OUT_DIR="SYNTH_QWEN-2.5-14B"

# MODEL="mistralai/Mistral-Nemo-Base-2407"
# OUT_DIR="SYNTH_MISTRAL-Nemo-Base-2407"

# MODEL="mistralai/Mistral-Nemo-Instruct-2407"
# OUT_DIR="SYNTH_MISTRAL-Nemo-Instruct-2407"

# Instruct models
# for i in `seq 1 4`; do
#     python synthetic_data_generator.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v4" 
# done

# Base models
# for i in `seq 1 2`; do
#     python synthetic_data_generator_base.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v2" 
# done

# Prompt v1
# for i in `seq 1 2`; do
#     python synthetic_data_generator_prompt_v1.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v1" 
# done

# Prompt v0
for i in `seq 1 2`; do
    python synthetic_data_generator_prompt_v0.py \
        --output_dir $OUT_DIR \
        --num_samples $NUM_SAMPLES \
        --model $MODEL \
        --dataset_config_name "v0" 
done


# python synthetic_data_generator.py \
#         --output_dir $OUT_DIR \
#         --num_samples $NUM_SAMPLES \
#         --model $MODEL \
#         --dataset_config_name "v2" 

# Qwen 14b: ; started 20:46:30, saved at 22:15:40
# Qwen 7b: started 19:57; inference completed 20:43:05
# Mistral: started 16:18:21;
# ctrl b [ q

# Qwen 14b base - 4h, fewer samples