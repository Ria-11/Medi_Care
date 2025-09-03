import os
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
# used foer splitting text into chunks
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

from app.config.config import DATA_PATH
from app.config.config import CHUNK_SIZE, CHUNK_OVERLAP

logger=get_logger(__name__)


def load_pdf_files():
    try:
        if not os.path.exists(DATA_PATH):
            raise CustomException(f"The specified data path does not exist")
        
        logger.info(f"Loading PDF files from {DATA_PATH}")

        loader = DirectoryLoader(DATA_PATH, glob="*.pdf", loader_cls=PyPDFLoader)
        documents=loader.load()


        if not documents:
            logger.warning("No PDF documents found in the specified directory.")
        else:
            logger.info(f"Succesful fetched {len(documents)} documents")
        return documents

    except Exception as e:  
         error_message= CustomException("Failed to load PDF",e)
         logger.error(str(error_message))     
         return []


def create_text_chunks(documents):
    try:
        if not documents:
            raise CustomException("No documents to process for text chunking.")
        
        logger.info(f"splitting{len(documents)} documents into chunks")      
        text_splitter=RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP)
            
        text_chunks=text_splitter.split_documents(documents)
        logger.info(f"Generated {len(text_chunks)} text chunks")

        return text_chunks

    except Exception as e:  
         error_message= CustomException("Failed to generate chunks",e)
         logger.error(str(error_message))     
         return []
