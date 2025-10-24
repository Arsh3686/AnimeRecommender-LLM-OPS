import os

# Windows fix for Pebblo / langchain_community
if "PWD" not in os.environ:
    os.environ["PWD"] = os.getcwd()

from langchain_classic.chains.retrieval_qa.base import RetrievalQA
from langchain_groq import ChatGroq
from src.prompt_template import get_anime_prompt

class AnimeRecommender:
    def __init__(self, retriever, api_key:str, model_name:str):
        self.llm = ChatGroq(api_key=api_key, model_name=model_name, temperature = 0) # temperature 0 means no randomness in response
        self.prompt = get_anime_prompt()
        self.qa_chain = RetrievalQA.from_chain_type(
            llm = self.llm,
            chain_type = "stuff", 
            retriever = retriever, #it will load the top 5 most similar documents and feed it to the prompt and then on that prompt llm will generate the response
            return_source_documents = True,
            chain_type_kwargs = {"prompt": self.prompt}
        )
    
    def get_recomendation(self, question:str):
        
        result = self.qa_chain.invoke({"query": question})
        return result.get("result", "Sorry, I don't know the answer to that question.")