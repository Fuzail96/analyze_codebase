import json5
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate, HumanMessagePromptTemplate
from config import HF_API_TOKEN, LLM_REPO_ID, MAX_NEW_TOKENS

# Base LLM endpoint
hf_llm = HuggingFaceEndpoint(
    repo_id=LLM_REPO_ID,
    huggingfacehub_api_token=HF_API_TOKEN,
    temperature=0.2,
    max_new_tokens=MAX_NEW_TOKENS,
)

# Wrap for conversational interface
chat_model = ChatHuggingFace(llm=hf_llm)

# Chat prompt template
chat_prompt = ChatPromptTemplate.from_messages([
    HumanMessagePromptTemplate.from_template("""
You are a senior software engineer analyzing a codebase.

Given the following source code:
{chunk}

Return a VALID JSON object with:
{{
  "high_level_overview": "Overall purpose inferred from this code",
  "components": [
    {{
      "name": "Function / Class / Module name",
      "signature": "Signature if available",
      "description": "What it does"
    }}
  ],
  "complexity_notes": "Notable complexity or risks"
}}

Return JSON only.
""")
])


def extract_json_loose(text: str) -> str | None:
    """
    Extracts JSON-like text up to the last closing brace.
    """
    last_brace = text.rfind("}")
    if last_brace != -1:
        return text[:last_brace + 1]
    return None


def analyze_chunk(chunk: str) -> dict:
    """
    Sends a code chunk to the LLM and safely parses JSON.
    """
    try:
        messages = chat_prompt.format_messages(chunk=chunk)
        response = chat_model.invoke(messages)
        text = response.content
    except Exception as e:
        print("LLM call failed:", e)
        return {}

    json_text = extract_json_loose(text)
    if json_text:
        # fix common LLM escapes
        json_text = json_text.replace("\\_", "_")
        try:
            return json5.loads(json_text)
        except Exception as e:
            print("Failed to parse JSON5:", e)
            print("Raw response:", text)
            return {}
    else:
        print("No JSON found in LLM response:", text)
        return {}
