
from groq import Groq
from extractor import extract_text
from formatter import format_for_accountant
from prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE
import json
import os
import re

INPUT_FOLDER = "input_docs"
OUTPUT_FOLDER = "outputs"

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
MAX_CHARS = 8000  # safe for Groq free tier


def process_all_pdfs():
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    for filename in os.listdir(INPUT_FOLDER):
        if not filename.lower().endswith(".pdf"):
            continue

        pdf_path = os.path.join(INPUT_FOLDER, filename)

        try:
            result = process_pdf(pdf_path)
            output = format_for_accountant(result)

            output_filename = filename.replace(".pdf", "_summary.txt")
            output_path = os.path.join(OUTPUT_FOLDER, output_filename)

            with open(output_path, "w") as f:
                f.write(output)

            print(f"✅ Processed: {filename}")

        except Exception as e:
            print(f"⚠️ Skipped {filename}: {str(e)}")

def extract_json(text):
    """
    Extract first JSON object from model output
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in model response")
    return json.loads(match.group())

def process_pdf(pdf_path):
    full_text = extract_text(pdf_path)
    text = full_text[:MAX_CHARS]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": USER_PROMPT_TEMPLATE.format(document_text=text)
            }
        ],
        temperature=0.1
    )

    raw_output = response.choices[0].message.content
    return extract_json(raw_output)

if __name__ == "__main__":
    process_all_pdfs()

   
