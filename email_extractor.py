import re

def extract_emails(text):
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    return re.findall(pattern, text)

# Example usage
sample_text = "Contact us at yuvraj3092003@gmail.com or support@openai.com"
emails = extract_emails(sample_text)
print("Extracted Emails:", emails)