from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
    PINECONE_INDEX = os.getenv("PINECONE_INDEX", "patrika-web-index")  # For chat_router
    PINECONE_UNSTRUCTURED_INDEX = os.getenv("PINECONE_UNSTRUCTURED_INDEX", "patrika-unstructured-index")  # For unstructured_chatbot
    PINECONE_CLOUD = os.getenv("PINECONE_CLOUD", "aws")
    PINECONE_REGION = os.getenv("PINECONE_REGION", "us-east-1")
    AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
    AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
    AWS_S3_BUCKET_NAME = os.getenv("AWS_S3_BUCKET_NAME", "erp-adportal-stage")


RANDOM_SEED = 42
TEST_SIZE = 0.2

BEST_MODEL_FILENAME = "app/models/best_model.pkl"
VECTORIZER_FILENAME = "app/models/intent_vectorizer.pkl"

# from dotenv import load_dotenv
# import os

# load_dotenv()


# class Settings:
#     GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
#     PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
#     PINECONE_INDEX = os.getenv("PINECONE_INDEX","patrika-web-index")
#     PINECONE_CLOUD = os.getenv("PINECONE_CLOUD","aws")
#     PINECONE_REGION = os.getenv("PINECONE_REGION","us-east-1")
#     AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
#     AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
#     AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")
#     AWS_S3_BUCKET_NAME = os.getenv("AWS_S3_BUCKET_NAME", "erp-adportal-stage")


# RANDOM_SEED = 42
# TEST_SIZE = 0.2

# BEST_MODEL_FILENAME = "app/models/best_model.pkl"
# VECTORIZER_FILENAME = "app/models/intent_vectorizer.pkl"
    
