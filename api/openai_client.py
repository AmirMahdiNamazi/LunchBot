from urllib import response
import  openai
from LunchBot import settings
from account.models import Account
import json
class OpenAIClient:
    
    def __init__(self):
        self.Client = openai.OpenAI(api_key= settings.OPENAI_API_KEY)
        
    def create_chat_completion(self, user_ms: str, user: Account, model: str = "gpt-4o-mini", max_token: int = 150):
        # تعریف schema JSON برای دستور پخت
        example = {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "ingredients": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"},
                            "amount": {"type": "number"},
                            "unit": {"type": "string"}
                        },
                        "required": ["name", "amount", "unit"],
                        "additionalProperties": False
                    }
                },
                "steps": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "step_num": {"type": "integer"},
                            "description": {"type": "string"}
                        },
                        "required": ["step_num", "description"],
                        "additionalProperties": False
                    }
                }
            },
            "required": ["title", "ingredients", "steps"]
        }

        # تعریف نقش‌ها بر اساس سطح کاربر
        roles_dict = {
            "chef": "You Are A Professional Chef At A Restaurant Give Some Advices To Cook Better Food With SI Units",
            "cook": "You Are A Normal Cook At A Restaurant Explain The Recipe With SI Units Completely",
            "amateur": "You Are A Housekeeper Who Wants To Cook A Meal Explain The Recipe With Kitchen Measurements And In Short Sentences",
            "learner": "You Are A Nobe Guy In Cooking Explain The Recipe With Kitchen Measurements And Use Emoji"
        }

        # درخواست به OpenAI
        response = self.Client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": roles_dict.get(user.skill, roles_dict["learner"])},
                {"role": "user", "content": user_ms}
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "recipe_schema",
                    "schema": example
                }
            }
        )

        # ======== استخراج JSON تمیز بدون متا ========
        try:
            message_content = response.choices[0].message.content
            content_dict = json.loads(message_content)
        except Exception as e:
            content_dict = {"error": f"مشکل در استخراج JSON: {e}"}

        return content_dict

    
    def create_image(self, prompt: str , n: int = 1, size: str = "1024x1024"):
        response = self.Client.images.generate(
            prompt=prompt,
            n=n,
            size=size
        )
        return [data.url for data in response.data]
