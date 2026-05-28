import os
from dotenv import load_dotenv
try:
    import google.generativeai as genai
except ImportError:  # pragma: no cover - handle missing dependency gracefully
    genai = None

# Load environment variables
load_dotenv()

# Configure Gemini API
if genai is None:
    raise ImportError(
        "The package 'google-generative-ai' (google.generativeai) is not installed.\n"
        "Install it with: pip install google-generative-ai"
    )

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Load Gemini model
model = genai.GenerativeModel(
    "models/gemini-1.5-flash"
)

# --------------------------------
# Ask Dataset Questions
# --------------------------------

def ask_dataset(df, query):

    dataset_preview = df.head(20).to_string()

    prompt = f"""
    You are a data analyst AI.

    Dataset Preview:
    {dataset_preview}

    User Question:
    {query}
    """

    response = model.generate_content(
        prompt
    )

    return response.text