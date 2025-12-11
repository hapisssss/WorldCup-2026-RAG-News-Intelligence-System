from transformers import AutoModelForCausalLM, AutoTokenizer


def generator_pipeline(prompt):

    path_model = "Qwen/Qwen2.5-1.5B-Instruct"   

    # Load model
    tokenizer = AutoTokenizer.from_pretrained(path_model)
    model = AutoModelForCausalLM.from_pretrained(
        path_model,
        dtype="auto",
        device_map=None
    )

    # Build chat format
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Answer concisely."},
        {"role": "user", "content": prompt}
    ]

    inputs_text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
    )

    inputs = tokenizer(inputs_text, return_tensors="pt").to(model.device)

    # Generate (robust settings)
    outputs = model.generate(
        **inputs,
        max_new_tokens=80,
        temperature=0.0,          # deterministik
        top_p=1.0,
        do_sample=False,          # tidak randomness
        repetition_penalty=1.2    # anti looping
    )

    # Remove prompt
    output_ids = outputs[0][inputs["input_ids"].shape[1]:]

    # Decode
    response = tokenizer.decode(output_ids, skip_special_tokens=True)
    return response







