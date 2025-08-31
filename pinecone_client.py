import os
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv

# pinecone-client v5
from pinecone import Pinecone, ServerlessSpec


load_dotenv()


class PineconeClient:
    def __init__(
        self,
        api_key: Optional[str] = None,
        index_name: Optional[str] = None,
        cloud: str = "aws",
        region: str = "us-east-1",
    ) -> None:
        self.api_key = api_key or os.getenv("PINECONE_API_KEY")
        self.index_name = index_name or os.getenv("PINECONE_INDEX", "mini-rag-index")
        self.cloud = os.getenv("PINECONE_CLOUD", cloud)
        self.region = os.getenv("PINECONE_REGION", region)
        if not self.api_key:
            raise ValueError("PINECONE_API_KEY is required")
        self.pc = Pinecone(api_key=self.api_key)
        self._index = None

    def ensure_index(self, dimension: int, metric: str = "cosine") -> None:
        indexes = {idx["name"] for idx in self.pc.list_indexes()}
        if self.index_name not in indexes:
            self.pc.create_index(
                name=self.index_name,
                dimension=dimension,
                metric=metric,
                spec=ServerlessSpec(cloud=self.cloud, region=self.region),
            )
        # Connect to index
        self._index = self.pc.Index(self.index_name)

    @property
    def index(self):
        if self._index is None:
            self._index = self.pc.Index(self.index_name)
        return self._index

    def upsert_embeddings(self, items: List[Dict[str, Any]]) -> None:
        # items: {id: str, values: List[float], metadata: dict}
        self.index.upsert(vectors=items)

    def query(self, vector: List[float], top_k: int = 5, filter: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        return self.index.query(vector=vector, top_k=top_k, include_metadata=True, filter=filter)

