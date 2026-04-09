def generate_complaint_help(product):
    product_name = (product or "").strip()
    if not product_name:
        return "Please provide the product name and explain the issue clearly."

    return (
        f"For your {product_name} complaint, include the purchase date, "
        "problem details, troubleshooting already tried, and the resolution you want."
    )

# Make sure Ollama is running locally:
# ollama run llama3
# AI Helper Function
# import requests
# def generate_complaint_help(product):
#  response = requests.post(
#  "http://localhost:11434/api/generate",
#  json={
#  "model": "llama3",
#  "prompt": f"How to write a complaint for a defective {product}?",
#  "stream": False
#  }
#  )
#  return response.json()['response']