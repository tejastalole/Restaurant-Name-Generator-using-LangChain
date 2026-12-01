from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain
from langchain_classic.chains import SequentialChain

from secret_key import GROQ_API_KEY

import os

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.7)


def generate_restaurant_name_and_items(cuisine):
    # Chain 1: Generate restaurant name
    prompt_template_name = PromptTemplate(
        input_variables=["cuisine"],
        template="""
        Suggest exactly ONE creative and attractive restaurant name
        for a restaurant serving {cuisine} cuisine.
        Return only the restaurant name.
        Do not provide explanations or additional text.
        """
    )
    name_chain = LLMChain(llm=llm, prompt=prompt_template_name, output_key="restaurant_name")

    # Chain 2: Generate menu items
    prompt_template_menu = PromptTemplate(
        input_variables=["restaurant_name"],
        template="""
        Generate exactly 5 popular menu items for the restaurant
        named {restaurant_name}.

        Return only the 5 menu items.
        Each item must be on a separate line.
        Do not include descriptions or explanations.
        """
    )
    food_items_chain = LLMChain(llm=llm, prompt=prompt_template_menu, output_key="menu_items")

    # Sequential chain
    chain = SequentialChain(
        chains=[name_chain, food_items_chain],
        input_variables=["cuisine"],
        output_variables=["restaurant_name", "menu_items"]
    )

    response = chain({"cuisine": cuisine})

    return response


if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))