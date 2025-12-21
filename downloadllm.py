from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Easiest, fastest, always accessible model
model_name = "Qwen/Qwen2.5-0.5B-Instruct"

print("Downloading model...")

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float32,
    device_map="cpu"
)

print("Model ready!")

while True:
    query = input("\nAsk: ")
    inputs = tokenizer(query, return_tensors="pt")
    output = model.generate(**inputs, max_new_tokens=200)
    print("\nAnswer:", tokenizer.decode(output[0], skip_special_tokens=True))
