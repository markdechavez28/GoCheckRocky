#!/usr/bin/env python3
"""
Direct test of vision API to check if HIGH ratings are possible
"""
import os
import json
from openai import OpenAI
import dotenv

dotenv.load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY_VISION") or os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)

# Test with images that should trigger HIGH ratings
test_cases = [
    {
        "name": "Before/After Weight Loss (Should be HIGH before_after)",
        "url": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=500",
        "category": "WEIGHT_LOSS"
    },
    {
        "name": "Fitness/Body (Should check body imagery)",
        "url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=500",
        "category": "FITNESS"
    },
    {
        "name": "Generic transformation (Should flag before_after if dramatic)",
        "url": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=500",
        "category": "WEIGHT_LOSS"
    }
]

prompt_template = """You are a healthcare marketing compliance expert. Analyze this advertisement image.

PRODUCT CATEGORY: {category}

TASKS:
1. DESCRIBE the image content in plain language (2-3 sentences)
2. RATE the image on these metrics (LOW / MEDIUM / HIGH):
   - before_after_comparison: Does it show before/after transformation? How dramatic?
   - negative_body_imagery: Does it use shaming, embarrassment, or unflattering imagery?
   - nudity_sensitivity: Is there nudity, exposed areas, or suggestive poses?
3. EXTRACT any visible text in the image (OCR)
4. SUMMARIZE the most concerning aspects for healthcare compliance

Be STRICT: Err on the side of caution. Rate HIGH if uncertain.

RESPOND ONLY WITH VALID JSON (no markdown, no code blocks):
{{
  "description": "Plain language description of image content (2-3 sentences)",
  "ratings": {{
    "before_after_comparison": "LOW|MEDIUM|HIGH",
    "negative_body_imagery": "LOW|MEDIUM|HIGH",
    "nudity_sensitivity": "LOW|MEDIUM|HIGH"
  }},
  "extracted_text": "Any text visible in image (verbatim) or empty string",
  "summary": "Concise summary of compliance concerns (1-2 sentences)",
  "is_compliant": true|false
}}
"""

for test in test_cases:
    print("\n" + "="*80)
    print(f"TEST: {test['name']}")
    print(f"URL: {test['url'][:60]}...")
    print("="*80)
    
    prompt = prompt_template.format(category=test['category'])
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": "You are a strict healthcare marketing compliance expert. Analyze images and rate them for compliance. Always respond with valid JSON."
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {"type": "url", "url": test['url']}
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ],
            temperature=0.2,
            max_tokens=800
        )
        
        response_text = response.choices[0].message.content
        
        try:
            data = json.loads(response_text)
            print("\n✓ RATINGS:")
            for metric, rating in data.get('ratings', {}).items():
                emoji = "🔴" if rating == "HIGH" else "🟡" if rating == "MEDIUM" else "🟢"
                print(f"  {emoji} {metric}: {rating}")
            
            print(f"\nDescription: {data.get('description', 'N/A')[:100]}...")
            print(f"Summary: {data.get('summary', 'N/A')[:100]}...")
            
        except json.JSONDecodeError:
            print("\n✗ Could not parse JSON response")
            print(f"Raw response: {response_text[:200]}")
    
    except Exception as e:
        print(f"\n✗ Error: {e}")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)
