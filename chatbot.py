from openai import AzureOpenAI
from pdf_processor import extract_text_from_pdf  # Ensure this function exists

# Hardcoded Azure OpenAI configuration (for demonstration only)
endpoint = "https://janga-mbdhj16r-swedencentral.cognitiveservices.azure.com/"
deployment = "gpt-4"
api_key = "GCQfTzxRb2W3JFIlH7iERL4HccO2bXALRnQRWoxOZoOwEARbKb4nJQQJ99BFACfhMk5XJ3w3AAAAACOGAezc"
api_version = "2024-12-01-preview"

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=api_key,
)

def chatbot(pdf_text, user_query):
    response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that answers questions based on the provided PDF content.",
            },
            {
                "role": "user",
                "content": f"The following is the content of a PDF:\n\n{pdf_text}\n\nUser Query: {user_query}",
            }
        ],
        max_tokens=512,
        temperature=0.7,
        top_p=1.0,
        model=deployment
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    pdf_path = r"C:\Users\Jangala Srinivas Rao\Documents\CharanYS_CV.pdf"
    pdf_text = extract_text_from_pdf(pdf_path)
    print("PDF content loaded successfully.")

    while True:
        user_query = input("Ask a question (type 'exit' to quit): ")
        if user_query.lower() == "exit":
            break
        answer = chatbot(pdf_text, user_query)
        print(f"Chatbot: {answer}")