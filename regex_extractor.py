import re
import json
import sys
import os


# Check command-line arguments

if len(sys.argv) < 2:
    print("Usage: python regex_extractor.py <input_file>")
    sys.exit(1)

input_file = sys.argv[1]

if not os.path.isfile(input_file):
    print(f"Error: File '{input_file}' not found.")
    sys.exit(1)


# Load input text

text = """
Email: test@example.com
Website: https://example.com
Phone: 123-456-7890
Card: 1234-5678-9012-3456
Amount: $99.99
Time: 14:30
Hashtag: #Testing
<div class="box"></div>
"""



# Regex Patterns

email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
url_pattern = re.compile(r'https?://[^\s,]+')
phone_pattern = re.compile(r'(\(\d{3}\)\s?\d{3}[-.]\d{4}|\d{3}[-.]\d{3}[-.]\d{4})')
hashtag_pattern = re.compile(r'#\w+')
credit_card_pattern = re.compile(r'\b(?:\d{4}[-\s]?){3}\d{4}\b')
currency_pattern = re.compile(r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?')
time_pattern = re.compile(r'\b(?:[01]?\d|2[0-3]):[0-5]\d\s?(?:AM|PM|am|pm)?\b')
html_pattern = re.compile(r'<[^>]+>')


# Extraction Functions

def extract_emails(text):
    emails = email_pattern.findall(text)
    return [e[0] + "****@" + e.split("@")[1] for e in emails]

def extract_urls(text):
    return url_pattern.findall(text)

def extract_phones(text):
    phones = phone_pattern.findall(text)
    masked = [re.sub(r'(\d{3})[-.](\d{3})[-.](\d{4})', r'\1-***-\3', p) for p in phones]
    return masked

def extract_hashtags(text):
    return hashtag_pattern.findall(text)

def extract_credit_cards(text):
    cards = credit_card_pattern.findall(text)
    masked = [re.sub(r'\d{12}(\d{4})', r'**** **** **** \1', c.replace("-", " ").replace("  ", " ")) for c in cards]
    return masked

def extract_currency(text):
    return currency_pattern.findall(text)

def extract_times(text):
    return time_pattern.findall(text)

def extract_html_tags(text):
    return html_pattern.findall(text)


# Run Extraction

output = {
    "emails": extract_emails(text),
    "urls": extract_urls(text),
    "phones": extract_phones(text),
    "hashtags": extract_hashtags(text),
    "credit_cards": extract_credit_cards(text),
    "currency": extract_currency(text),
    "times": extract_times(text),
    "html_tags": extract_html_tags(text)
}


# Save output to JSON file

os.makedirs("sample_outputs", exist_ok=True)
output_file = "sample_outputs/output.json"

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(output, f, indent=4)

print(f"Extraction complete! Output saved to {output_file}")
print(json.dumps(output, indent=4))
