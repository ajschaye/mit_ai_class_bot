import dotenv
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings

dotenv.load_dotenv()

_db = None

def get_embedding():
    return OpenAIEmbeddings()

def get_pdf_documents():
    DATA_FOLDER = "data"
    print('getting pdfs from {}'.format(DATA_FOLDER))
    loader = PyPDFDirectoryLoader(DATA_FOLDER)
    docs = loader.load()
    print('docs loaded')
    return docs

def split_text(documents):
    print('splitting text')
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=0,
        length_function=len
    )
    splits = text_splitter.split_documents(documents)
    print('done splitting text')
    return splits

def create_db():
    print('creating db')
    splits = split_text(get_pdf_documents())
    if not splits:
        raise ValueError("No text found in the data folder. Please add a pdf that contains text.")
    db = InMemoryVectorStore.from_documents(splits, get_embedding())
    print('done creating db')
    return db

def rebuild_db():
    global _db
    _db = create_db()
    return _db

def get_db():
    return _db if _db is not None else rebuild_db()
