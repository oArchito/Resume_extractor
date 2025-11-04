import os, requests

HF_API_KEY = os.getenv("HF_API_KEY")
HF_EXTRACT_MODEL = os.getenv("HF_EXTRACT_MODEL")
HF_LLM_MODEL = os.getenv("HF_LLM_MODEL")

headers = {"Authorization": f"Bearer {HF_API_KEY}"}


def call_model(model, prompt):
    res = requests.post(
        f"https://api-inference.huggingface.co/models/{model}",
        headers=headers,
        json={"inputs": prompt},
    )
    data = res.json()
    return data[0]["generated_text"] if isinstance(data, list) else ""


def extract_json_from_text(text):
    prompt = f"Extract candidate details in JSON format:\n{text}\n\nJSON:"
    return call_model(HF_EXTRACT_MODEL, prompt)


def ask_llm(question, context):
    prompt = f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    return call_model(HF_LLM_MODEL, prompt)
