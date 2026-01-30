from backend.schemas import DesignResponse
import json
import re
from openai import OpenAI

class LLMService:
    def __init__(self):
        # Configure OpenRouter API
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key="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"
        )
        self.model = "google/gemini-flash-1.5"
        print(f"✅ OpenRouter API initialized with model: {self.model}")

    async def process_prompt(self, prompt: str) -> DesignResponse:
        """Process user prompt with Gemini API and return structured design data."""
        
        print(f"\n🔵 Processing prompt: {prompt}")
        
        full_prompt = f"""You are an expert piping and mechanical engineering CAD designer. 
Convert this description into a JSON structure for a 3D piping system.

REQUIRED JSON FORMAT (respond with ONLY this JSON, nothing else):
{{
  "components": [
    {{
      "id": "p1",
      "type": "pipe",
      "start": [0.0, 0.0, 0.0],
      "end": [10.0, 0.0, 0.0],
      "diameter": 0.5,
      "material": "Carbon Steel"
    }},
    {{
      "id": "v1",
      "type": "valve",
      "position": [5.0, 0.0, 0.0],
      "valve_type": "gate"
    }},
    {{
      "id": "t1",
      "type": "tank",
      "center": [15.0, 0.0, 0.0],
      "radius": 2.0,
      "height": 5.0
    }}
  ]
}}

RULES:
1. Component types: "pipe", "valve", "tank"
2. Valve types: "gate", "ball", "check", "globe"
3. Materials: "Carbon Steel", "Stainless Steel", "PVC", "Copper"
4. Use realistic dimensions in meters
5. Start from origin [0, 0, 0] and layout logically in 3D space
6. Connect pipes to valves and tanks properly
7. Give sequential IDs: p1, p2, p3, v1, v2, t1, t2, etc.
8. Return ONLY valid JSON with no explanations or markdown

USER DESCRIPTION: {prompt}"""

        # Generate content with OpenRouter
        print(f"🟡 Calling OpenRouter API with model: {self.model}...")
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": full_prompt}
            ],
            temperature=0.3
        )
        
        response_text = response.choices[0].message.content.strip()
        print(f"🟢 API raw response:\n{response_text}\n")
        
        # Clean up response - remove any markdown formatting
        response_text = re.sub(r'^```json\s*', '', response_text)
        response_text = re.sub(r'^```\s*', '', response_text)
        response_text = re.sub(r'\s*```$', '', response_text)
        response_text = response_text.strip()
        
        # Parse JSON
        design_data = json.loads(response_text)
        
        print(f"✅ Successfully parsed design with {len(design_data['components'])} components")
        
        return DesignResponse(**design_data)
