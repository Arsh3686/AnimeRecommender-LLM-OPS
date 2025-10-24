import streamlit as st
from pipeline.pipeline import AnimeRecomendationPipeline
from utils.logger import get_logger
from utils.custom_exception import CustomException
from dotenv import load_dotenv

get_logger(__name__)

st.set_page_config(page_title="Anime Recommender", layout="wide")
load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecomendationPipeline()

pipeline = init_pipeline()

st.title("Anime Recommender")

query = st.text_input("Enter your query:")

if query:
    with st.spinner("Thinking..."):
        response = pipeline.recommend(query=query)
        st.markdown("### Recomendations")
        st.write(response)