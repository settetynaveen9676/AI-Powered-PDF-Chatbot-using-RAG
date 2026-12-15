\# AI-Powered PDF Chatbot using RAG



A Generative AI Document Assistant that enables users to upload PDF documents and interact with their content using natural language queries.



\## Features



\- Multiple PDF document uploads

\- Automated PDF text extraction

\- Intelligent text chunking

\- Semantic search using FAISS

\- Hugging Face sentence embeddings

\- Retrieval-Augmented Generation (RAG)

\- Google Gemini-powered answer generation

\- Interactive Streamlit interface

\- Automated unit testing using Pytest

\- Secure API key configuration using environment variables



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Application development |

| LangChain | RAG pipeline |

| Google Gemini 3.5 Flash Lite | Answer generation |

| FAISS | Vector similarity search |

| Hugging Face | Text embeddings |

| PyPDF | PDF text extraction |

| Streamlit | Web interface |

| Pytest | Automated testing |



\## System Architecture



```text

PDF Upload

&#x20;   |

Text Extraction

&#x20;   |

Text Chunking

&#x20;   |

Hugging Face Embeddings

&#x20;   |

FAISS Vector Store

&#x20;   |

Relevant Context Retrieval

&#x20;   |

Google Gemini LLM

&#x20;   |

AI-Generated Answer

```



\## Installation



```bash

python -m venv venv

```



Activate the virtual environment on Windows:



```bash

venv\\Scripts\\activate

pip install -r requirements.txt

```



Create a `.env` file:



```env

GOOGLE\_API\_KEY=your\_api\_key

```



\## Run the Application



```bash

python -m streamlit run app.py

```



Open http://localhost:8501 in your browser.



\## Automated Testing



```bash

python -m pytest tests -v

```



| Test Case | Status |

|---|---|

| Empty PDF list | Passed |

| Text chunking | Passed |

| Empty text | Passed |

| Chunk size | Passed |

| Content preservation | Passed |



\*\*Test Results: 5/5 Passed\*\*



\## Future Enhancements



\- Conversation history

\- Document source citations

\- REST API integration

\- Docker containerization

\- Cloud deployment

\- RAG accuracy evaluation



\## Author



Setteti Naveen Kumar Reddy

