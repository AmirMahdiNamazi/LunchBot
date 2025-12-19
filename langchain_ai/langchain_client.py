from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableSequence
from pydantic import BaseModel
from typing import List

class Ingredient(BaseModel):
    name: str
    amount: float
    unit: str

class Step(BaseModel):
    step_num: int
    description: str

class AnswerSchema(BaseModel):
    title: str
    ingredients: List[Ingredient]
    steps: List[Step]

class LangChainAIClient:
    def __init__(self, user):
        self.user = user


        self.model = ChatOpenAI(temperature=0.7, model="gpt-4o-mini")


        self.parser = PydanticOutputParser(pydantic_object=AnswerSchema)


        self.roles_dict = {
            "chef": "You are a professional chef. Give advanced tips using SI units.",
            "cook": "You are a restaurant cook. Explain the recipe clearly using SI units.",
            "amateur": "You are a home cook. Use kitchen measurements and short sentences.",
            "learner": "You are a beginner cook. Use kitchen measurements and emojis."
        }

        self.prompt = PromptTemplate(
            template=(
                self.roles_dict.get(user.skill, self.roles_dict["learner"])
                + "\nAnswer the question below.\n"
                + "{format_instructions}\n\n"
                + "Question: {question}"
            ),
            input_variables=["question"],
            partial_variables={"format_instructions": self.parser.get_format_instructions()}
        )


        self.chain = RunnableSequence(self.prompt, self.model, self.parser)


    def start_chatting(self, question: str):
        result = self.chain.invoke({"question": question})
        return result.dict()
