"""Optional real local model inference. First use downloads model assets, no API key."""
from fastembed import TextEmbedding
import numpy as np
class LocalEmbedder:
    def __init__(self,model_name='BAAI/bge-small-en-v1.5',cache_dir=None):
        self.model=TextEmbedding(model_name=model_name,cache_dir=cache_dir,threads=2)
    def __call__(self,texts):return np.asarray(list(self.model.embed(list(texts))),dtype=float)
