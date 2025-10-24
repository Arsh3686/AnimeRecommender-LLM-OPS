from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()
logger = get_logger(__name__)

def main():
    try:
        logger.info("Building Recomendation Pipeline..")

        original_csv_path = "data/anime_with_synopsis.csv"
        processed_csv_path = "data/processed_anime.csv"

        data_loader = AnimeDataLoader(original_csv_path=original_csv_path, processed_csv_path=processed_csv_path)
        processed_csv_path = data_loader.load_and_process_csv()

        logger.info("Data loaded and processed successfully")

        vector_build = VectorStoreBuilder(csv_path=processed_csv_path, persist_directory="chroma_db")
        vector_build.build_and_save_vector_store()

        logger.info("Vector store built and saved successfully")

        logger.info("Recomendation Pipeline built successfully")
    
    except Exception as e:
        logger.error("Error while building Recomendation Pipeline")
        raise CustomException(f"Error while building Recomendation Pipeline: {str(e)}", e)
    
if __name__ == "__main__":
    main()