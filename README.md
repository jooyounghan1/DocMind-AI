## Development Log

### Day 1 - PDF Text Extraction
- Set up the Python development environment.
- Initialized the Git and GitHub repository.
- Implemented PDF text extraction using PyMuPDF.
- Added page numbering and character counting.
- Created a basic Streamlit interface for PDF uploads.

### Day 2 - Text Preprocessing
- Implemented a reusable text preprocessing module.
- Removed unnecessary whitespace and line breaks.
- Compared character counts before and after preprocessing.
- Calculated the text reduction rate.
- Added functionality to save cleaned text.
- Added automated preprocessing tests.

### Day 3 - Text Chunking
- Implemented fixed-size text chunking.
- Added overlapping text segments.
- Compared different chunk sizes.
- Calculated the average chunk length.
- Added validation for invalid chunking parameters.
- Added automated chunking tests.

### Day 4 - Streamlit Integration
- Integrated PDF extraction, preprocessing, and chunking.
- Added configurable chunk size and overlap sliders.
- Implemented document statistics using Streamlit metrics.
- Added expandable chunk previews.
- Added a warning for missing PDF uploads.

### Day 5 - Chunk Metadata and JSON Serialization

- Implemented structured chunk metadata generation.
- Added chunk IDs, document sources, and text lengths.
- Stored chunk size and overlap parameters.
- Implemented JSON serialization and export functionality.
- Integrated metadata into the Streamlit dashboard.
- Added metadata count and maximum chunk length metrics.
- Implemented replacement character detection for PDF extraction.
- Improved chunk text visualization.

### Day 6 - Session State Management

- Implemented Streamlit session state management.
- Preserved document analysis results across reruns.
- Stored document metadata and chunking settings.
- Added analysis reset functionality.
- Added warnings for changed analysis settings.
- Implemented document-change detection.
- Tested analysis result persistence.

### Day 7 - PDF Parser Refactoring and Document Identification

- Refactored PDF extraction into a dedicated module.
- Improved separation of UI and document processing logic.
- Implemented SHA-256-based document identification.
- Improved document-change detection.
- Added document ID visualization.
- Added automated document identification tests.
- Improved project maintainability and modularity.

### Day 8 - Text Embeddings and Semantic Similarity

- Integrated a multilingual Sentence Transformer model.
- Implemented a reusable embedding engine.
- Generated 384-dimensional text embeddings.
- Implemented vector normalization.
- Developed cosine similarity calculations.
- Implemented basic semantic search.
- Added automated similarity tests.
- Updated project dependencies.

### Day 9 - Semantic Document Retrieval

- Implemented a semantic document retrieval engine.
- Added cosine similarity-based ranking.
- Implemented configurable Top-K retrieval.
- Added best-match document extraction.
- Implemented minimum similarity filtering.
- Integrated semantic search with PDF documents.
- Added automated retrieval tests.

### Day 10 - FAISS Vector Search Engine

- Integrated FAISS for vector similarity search.
- Implemented the FaissRetriever class.
- Implemented vector indexing using IndexFlatIP.
- Applied L2 normalization for cosine similarity.
- Added vector count and dimension inspection.
- Implemented configurable Top-K retrieval.
- Added minimum similarity filtering.
- Implemented invalid input and empty index handling.
- Added automated FAISS retrieval tests.
- Updated project dependencies.

### Day 11 - FAISS Index Persistence

- Implemented FAISS index serialization.
- Implemented index loading and reuse.
- Added JSON-based document storage.
- Implemented custom storage directory selection.
- Added document and vector count validation.
- Implemented missing file exception handling.
- Added persistence consistency tests.
- Verified retrieval results before and after loading.
- Excluded local vector storage from Git.

### Day 12 - Document Management and Search UI

- Implemented SHA-256 document identification.
- Added document-specific storage paths.
- Implemented saved index existence checks.
- Built a Streamlit semantic search prototype.
- Integrated FAISS retrieval with Streamlit.
- Added configurable Top-K retrieval.
- Added minimum similarity filtering.
- Implemented resource caching.
- Added search result count display.
- Implemented empty query and missing file handling.
- Added automated document management tests.
- Verified existing retrieval and persistence functions.

### Day 13 - PDF Search System Integration

- Integrated PDF parsing and FAISS retrieval.
- Implemented automatic document processing.
- Added SHA-256-based document identification.
- Implemented persistent document-level caching.
- Added document metadata persistence.
- Implemented cache hit and cache miss handling.
- Built a Streamlit PDF search application.
- Added document and vector statistics.
- Added average chunk length calculation.
- Implemented empty PDF validation.
- Added PDF processing integration tests.
- Verified existing functionality through regression tests.

#### Current Limitations

- Single-document retrieval only.
- OCR is not supported yet.
- Cache invalidation for model and chunk settings
  is not implemented yet.
- LLM-based answer generation is not implemented yet.