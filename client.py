import google.generativeai as genai

# Configure API Key
genai.configure(api_key="AIzaSyBEdXqkG62Y2zE3mpwkUM4XGVoXLq-t7HM")

# Initialize the model
model = genai.GenerativeModel("gemini-pro")

# Generate response
response = model.generate_content("What is coding")
print(response.text)


