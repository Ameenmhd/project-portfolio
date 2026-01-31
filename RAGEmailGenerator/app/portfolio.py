import pandas as pd
import uuid
import chromadb

class Portfolio:
    # Fixed Windows path string error by using a raw string (r"...")
    def __init__(self, file_path=r"C:\Users\ASUS\Documents\LangChain\4\my_portfolio.csv"):
        self.file_path = file_path
        self.data = pd.read_csv(file_path)
        # Fixed typo: PersistantClient -> PersistentClient
        self.chroma_client = chromadb.PersistentClient("vectorstore")
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")

    def load_portfolio(self):
        if not self.collection.count():
            # Fixed NameError: df -> self.data
            for _, row in self.data.iterrows():
                # Fixed NameError: collection -> self.collection
                self.collection.add(
                    documents=row["Techstack"],
                    metadatas={"links": row["Links"]},
                    ids=[str(uuid.uuid4())]
                )
    
    # Renamed parameter to 'skills' to match its usage and the calling app
    def query_links(self, skills):
        # Handle case where skills list is empty
        if not skills:
            return []
            
        results = self.collection.query(
            query_texts=skills,
            n_results=2
        ).get("metadatas", [])
        
        # The query returns a list of lists. This flattens it and extracts the link.
        # e.g., [[{'links': 'url1'}], [{'links': 'url2'}]] -> ['url1', 'url2']
        if results:
            links = [meta['links'] for sublist in results for meta in sublist]
            return links
        return []