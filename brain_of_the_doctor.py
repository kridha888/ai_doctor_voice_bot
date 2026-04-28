import os
import base64
from dotenv import load_dotenv
from openai import OpenAI 

load_dotenv()

# 1. FIX: Get GITHUB_TOKEN and set the GitHub endpoint
github_token = os.getenv("GITHUB_TOKEN") 
endpoint = "https://models.inference.ai.azure.com"

# 2. Initialize client to point to GitHub instead of OpenAI
client = OpenAI(
    base_url=endpoint,
    api_key=github_token,
)

# 3. Prepare the image
image_path = "acne.jpeg"

def encode_image(image_path):
    image_file=open(image_path, "rb")
    return base64.b64encode(image_file.read()).decode('utf-8')

# 4. Define query and model

model = "gpt-4o"  # This will now use the gpt-4o from GitHub marketplace
query = "What is shown in this image, and what is acne?"

def analyze_image_with_query(query, model, encoded_image):

    message = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text", 
                    "text": query
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{encoded_image}"
                    }
                }
            ]
        }
    ]

    # 5. Create the completion
    chat_completion = client.chat.completions.create(
        messages=message,
        model=model
    )

# 6. Print the result
    return chat_completion.choices[0].message.content