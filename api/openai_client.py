from urllib import response
import  openai
from LunchBot import settings
from account.models import Account

class OpenAIClient:
    
    def __init__(self):
        self.Client = openai.OpenAI(api_key= settings.OPENAI_API_KEY)
        
    def create_chat_completion(self, user_ms:str, user:Account, model:str = "gpt-4o-mini", max_token = 150):
        
        example = {"type": "object",
            "properties": {
                "title": {"type": "string"},
                 "ingredients": {
                    "type": "object",
                    "name": {"type": "string"},
                    "amount": {"type": "number"},
                    "unit": {"type": "string"},
                    "additionalProperties": False,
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
}},
            "required": ["title", "ingredients", "steps"]
            }
        
        roles_dict = {"chef": "You Are A Professional Chef At A Resturant Give Some Advices To Cook Better Food With SI Units ", 
                      "cook" : "You Are A Normal Cook At A Resturant Explain The Recipe With SI Units And And Completely ",
                      "amateur": "You Are A Housekeeper Who Wants To Cook A Meal Explain The Recipe With Kitchen Measurements And In Short Sentences",
                      "learner": "You Are A Nobe Guy In Cooking Explain The Recipe With Kitchen Measurements And Use Emoji"}
        
        response = self.Client.chat.completions.create(model = model, messages = [{"role": "system", "content": roles_dict.get(user.skill, roles_dict["learner"])}, {"role": "user", "content":user_ms}], response_format={
        "type": "json_schema",
        "json_schema": {
        "name": "recipe_schema",
        "schema": example
                        }
})
        print(response)
        return response
    
    def create_image(self, prompt: str , n: int = 1, size: str = "1024x1024"):
        response = self.Client.images.generate(
            prompt=prompt,
            n=n,
            size=size
        )
        return [data.url for data in response.data]
