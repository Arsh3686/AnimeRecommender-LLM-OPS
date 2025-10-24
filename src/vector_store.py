from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings

from dotenv import load_dotenv
load_dotenv()

class VectorStoreBuilder:
    def __init__(self, csv_path:str, persist_directory:str="chroma_db"):
        self.csv_path = csv_path
        self.persist_directory = persist_directory
        self.embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    def build_and_save_vector_store(self):
            
            
            loader = CSVLoader(self.csv_path, encoding="utf-8", metadata_columns=[]) #last column is the page content and all others are metadata, because we have not defined any metadata columns

            documents = loader.load() # it will load the csv file

            text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0) # overlap 0 means no overlap of characters between chunks after 1000 characters
            docs = text_splitter.split_documents(documents) 

            vectorstore = Chroma.from_documents(docs, self.embedding, persist_directory=self.persist_directory)
            vectorstore.persist()
        
    def load_vector_store(self):
            return Chroma(persist_directory=self.persist_directory, embedding_function=self.embedding)
