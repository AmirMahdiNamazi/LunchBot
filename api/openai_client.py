import  openai
from LunchBot import settings
from  models import  AIAnswer, ChatBox
from account.models import Account

class OpenAIClient:
    
    def __init__(self):
        self.client = openai.OpenAI(openai_api_key= settings.OPENAI_API_KEY)
        
    def create_chat_completion(self, user_massage:str, user:Account, model:str = "gpt-5-mini", max_token = 150):
        
        example = {"type": "object",
            "properties": {
                "title": {"type": "string"},
                "description": {"type": "string"},
                "ingredients": {"type": "dictionary", "keys": {"type": "string"}, "values": {"type":"string"}},
                "steps": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["title","description" , "ingredients", "steps"]
            }
        
        roles_dict = {"chef": "You Are A Professional Chef At A Resturant Explain The Recipe With SI Units And Completely", 
                      "cook" : "You Are A Normal Cook At A Resturant Explain The Recipe With SI Units And In Short Sentences ",
                      "amateur": "You Are A Housekeeper Who Wants To Cook A Meal Explain The Recipe With Kitchen Measurements And In Short Sentences And Use Emoji",
                      "learner": "You Are A Nobe Guy In Cooking Explain The Recipe With Kitchen Measurements And Use Emoji"}
        
        answer = self.client.responses.create(model = model, massages = [{"role": "system", "content": roles_dict.get(user.skill)}, {"role": "user", "content":[{"type": "text", "text": user_massage}]}], structured_output = example)
        
        answer_img = openai.Image.create(
                prompt=user_massage,
                n=1,
                size="1024x1024"
            )
        
        imgs = [data['url'] for data in answer_img['data']]
        recipe = answer.output[0].content[0]
        
        ai_resualt = AIAnswer.objects.create(prompt = user_massage,user = user , openai_answer = recipe, role =user.skill ,imgs = imgs[0])
        ai_resualt.save()
        
        return ai_resualt