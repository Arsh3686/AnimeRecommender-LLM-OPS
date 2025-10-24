from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL_NAME 
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)


class AnimeRecomendationPipeline:
    def __init__(self, persist_directory="chroma_db"):
        try:
            logger.info("Initializing Recomendation Pipeline..")

            vector_build = VectorStoreBuilder(csv_path="", persist_directory=persist_directory) #to create a new vector store
            retriever = vector_build.load_vector_store().as_retriever() #to load the vector store and return a retriever which will look for most similar documents in the vector store Chroma

            self.recommender = AnimeRecommender(retriever=retriever,api_key=GROQ_API_KEY, model_name=MODEL_NAME) #to create a new instance of AnimeRecommender

            logger.info("Recomendation Pipeline initialized successfully")
        except Exception as e:
            logger.error("Error while initializing Recomendation Pipeline")
            raise CustomException(f"Error while initializing Recomendation Pipeline: ", e)
    
    def recommend(self, query:str):
        try:
            logger.info(f"Generating Recomendation for query: {query}")

            recommender = self.recommender.get_recomendation(question=query) #to generate the recomendation

            logger.info(f"Recomendation generated successfully for query: {query}")

            return recommender
        except Exception as e:
            logger.error(f"Error while generating Recomendation for query: {query}")
            raise CustomException(f"Error while generating Recomendation for query: {query}", e)
