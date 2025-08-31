from typing import List
import re


def _split_into_paragraphs(text: str) -> List[str]:
    """Split text into paragraphs based on double newlines"""
    blocks = re.split(r"\n\s*\n", text.strip())
    return [b.strip() for b in blocks if b.strip()]


def chunk_text(text: str, chunk_size: int = 800, chunk_overlap: int = 120) -> List[str]:
    """Split text into chunks with optional overlap"""
    if not text:
        return []

    # Simple approach: split by paragraphs first, then by size if needed
    paragraphs = _split_into_paragraphs(text)
    chunks = []
    
    for para in paragraphs:
        if len(para) <= chunk_size:
            # Paragraph fits in one chunk
            chunks.append(para)
        else:
            # Split long paragraph into chunks
            start = 0
            while start < len(para):
                end = min(start + chunk_size, len(para))
                chunk = para[start:end]
                if chunk.strip():
                    chunks.append(chunk.strip())
                start = end
    
    # Add overlap between chunks if requested
    if chunk_overlap > 0 and len(chunks) > 1:
        overlapped_chunks = []
        for i, chunk in enumerate(chunks):
            if i == 0:
                overlapped_chunks.append(chunk)
                continue
            
            # Add overlap from previous chunk
            prev_chunk = chunks[i - 1]
            overlap_size = min(chunk_overlap, len(prev_chunk))
            
            if overlap_size > 0:
                overlap_text = prev_chunk[-overlap_size:]
                overlapped_chunk = f"{overlap_text}\n\n{chunk}"
                overlapped_chunks.append(overlapped_chunk)
            else:
                overlapped_chunks.append(chunk)
        
        return overlapped_chunks
    
    return chunks
