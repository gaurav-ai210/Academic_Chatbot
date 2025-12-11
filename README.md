# 🎓 AI Study Assistant with RAG

A powerful Flask-based study assistant that uses RAG (Retrieval-Augmented Generation) to help students learn more effectively. Upload your study materials and get AI-powered assistance with context-aware answers, quizzes, flashcards, and personalized study plans.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

### 🤖 RAG-Powered Chat
- **Context-Aware Responses**: Answers based on YOUR uploaded study materials
- **Vector Search**: Semantic search across all your documents
- **Conversation Memory**: Maintains context throughout conversations
- **Multi-Model Support**: Works with OpenAI GPT-4 and Anthropic Claude

### 📚 Document Management
- **Multiple Formats**: Upload PDF, DOCX, and TXT files
- **Smart Chunking**: Automatically splits documents with intelligent overlap
- **Metadata Tracking**: Organize by category, subject, and source
- **Direct Text Input**: Paste notes directly without file upload

### 🎯 Study Enhancement Tools
- **📝 Summarization**: Generate concise summaries of study materials
- **❓ Quiz Generation**: Auto-create multiple-choice questions with explanations
- **🎴 Flashcards**: Generate study flashcards from any text
- **💡 Concept Explanation**: Get detailed explanations with relevant context
- **✍️ Note Improvement**: Clean up and organize messy notes
- **📅 Study Plans**: Create personalized study schedules
- **🔍 Gap Analysis**: Identify weak areas in your knowledge

### 📊 Knowledge Base
- **Vector Database**: ChromaDB for efficient semantic search
- **Statistics Dashboard**: Track uploaded documents and tokens
- **Search & Filter**: Find specific information across all materials
- **Easy Management**: View, search, and delete documents

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key (for GPT models)
- Anthropic API key (optional, for Claude models)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-study-assistant.git
cd ai-study-assistant
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**

Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=sk-your-openai-key-here
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key-here
FLASK_SECRET_KEY=your-secret-key-here
```

4. **Create required directories**
```bash
mkdir -p data/uploads data/chroma_db
```

5. **Run the application**
```bash
python app.py
```

The app will be available at `http://localhost:5000`

## 📁 Project Structure

```
ai-study-assistant/
├── app.py                          # Main Flask application
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (create this)
├── .gitignore                     # Git ignore file
├── services/
│   ├── ai_service.py              # AI model integration
│   ├── knowledge_service.py       # Traditional knowledge base
│   ├── memory_service.py          # Conversation memory
│   ├── rag_service.py             # RAG implementation
│   ├── document_processor.py      # Document parsing & chunking
│   └── study_enhancer.py          # Study tool generators
├── templates/
│   └── index.html                 # Frontend interface
├── static/
│   ├── css/
│   │   └── style.css              # Styles
│   └── js/
│       └── app.js                 # Frontend JavaScript
└── data/
    ├── uploads/                    # Uploaded files
    ├── chroma_db/                 # Vector database
    └── knowledge.json             # Traditional knowledge base
```

## 🎮 Usage Guide

### 1. Upload Study Materials

**Via File Upload:**
```bash
curl -X POST http://localhost:5000/api/upload-document \
  -F "file=@biology_textbook.pdf" \
  -F "category=Biology" \
  -F "subject=Cell Biology"
```

**Via Text Input:**
```bash
curl -X POST http://localhost:5000/api/upload-text \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Photosynthesis is the process...",
    "source_name": "Chapter 3 Notes",
    "category": "Biology",
    "subject": "Plant Biology"
  }'
```

### 2. Chat with RAG Context

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is photosynthesis?",
    "model": "openai",
    "use_rag": true
  }'
```

### 3. Generate Study Materials

**Create a Quiz:**
```bash
curl -X POST http://localhost:5000/api/enhance/quiz \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Your study material here...",
    "num_questions": 5,
    "model": "openai"
  }'
```

**Generate Flashcards:**
```bash
curl -X POST http://localhost:5000/api/enhance/flashcards \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Your study material here...",
    "num_cards": 10,
    "model": "openai"
  }'
```

**Create Study Plan:**
```bash
curl -X POST http://localhost:5000/api/enhance/study-plan \
  -H "Content-Type: application/json" \
  -d '{
    "topics": ["Calculus", "Linear Algebra", "Statistics"],
    "duration_days": 14,
    "model": "openai"
  }'
```

## 📡 API Reference

### Chat & Conversation

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/chat` | POST | Chat with AI using RAG context |
| `/api/history` | GET | Get conversation history |
| `/api/clear-history` | POST | Clear conversation history |

### Document Management

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/upload-document` | POST | Upload PDF/DOCX/TXT file |
| `/api/upload-text` | POST | Upload raw text |
| `/api/search-knowledge` | POST | Search knowledge base |
| `/api/list-documents` | GET | List all documents |
| `/api/delete-document/<id>` | DELETE | Delete specific document |
| `/api/knowledge-stats` | GET | Get knowledge base statistics |
| `/api/clear-knowledge` | POST | Clear all knowledge |

### Study Enhancement

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/enhance/summary` | POST | Generate summary |
| `/api/enhance/quiz` | POST | Generate quiz questions |
| `/api/enhance/flashcards` | POST | Generate flashcards |
| `/api/enhance/explain` | POST | Explain a concept |
| `/api/enhance/improve-notes` | POST | Improve notes |
| `/api/enhance/study-plan` | POST | Generate study plan |

### Traditional Knowledge

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/knowledge` | GET | Get traditional knowledge base |

## 🌐 Deploying to Render

### Step 1: Prepare Your Repository

1. **Create a `.gitignore` file:**
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Environment
.env
.env.local

# Data directories
data/uploads/*
!data/uploads/.gitkeep
data/chroma_db/*
!data/chroma_db/.gitkeep
data/*.json

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

2. **Create `render.yaml` (optional, for infrastructure as code):**
```yaml
services:
  - type: web
    name: ai-study-assistant
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: OPENAI_API_KEY
        sync: false
      - key: ANTHROPIC_API_KEY
        sync: false
      - key: FLASK_SECRET_KEY
        generateValue: true
```

3. **Update `requirements.txt` to include Gunicorn:**
```txt
# Add this line to requirements.txt
gunicorn==21.2.0
```

4. **Create `.gitkeep` files for empty directories:**
```bash
touch data/uploads/.gitkeep
touch data/chroma_db/.gitkeep
```

5. **Push to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/ai-study-assistant.git
git push -u origin main
```

### Step 2: Deploy on Render

1. **Sign up/Login to Render**
   - Go to https://render.com
   - Sign up or log in

2. **Create a New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the `ai-study-assistant` repository

3. **Configure the Service**

   **Basic Settings:**
   - **Name**: `ai-study-assistant`
   - **Environment**: `Python 3`
   - **Region**: Choose closest to you
   - **Branch**: `main`

   **Build Settings:**
   - **Build Command**: 
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command**: 
     ```bash
     gunicorn app:app --bind 0.0.0.0:$PORT
     ```

4. **Add Environment Variables**
   
   In the "Environment" section, add:
   
   | Key | Value |
   |-----|-------|
   | `OPENAI_API_KEY` | Your OpenAI API key |
   | `ANTHROPIC_API_KEY` | Your Anthropic API key |
   | `FLASK_SECRET_KEY` | Generate a random string |
   | `PYTHON_VERSION` | `3.11.0` |

   To generate a secret key in Python:
   ```python
   import secrets
   print(secrets.token_hex(32))
   ```

5. **Configure Instance Type**
   - **Free Tier**: Good for testing (limited RAM/CPU)
   - **Starter ($7/month)**: Recommended for production use
   - **Standard**: For heavy usage

6. **Create Web Service**
   - Click "Create Web Service"
   - Render will automatically deploy your app
   - Wait 5-10 minutes for first deployment

### Step 3: Configure for Production

1. **Update `app.py` for production:**

```python
# At the bottom of app.py, update:
if __name__ == '__main__':
    # Ensure data directories exist
    os.makedirs('data', exist_ok=True)
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # Use environment variable for port
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False') == 'True'
    
    app.run(debug=debug, host='0.0.0.0', port=port)
```

2. **Update `config.py`:**

```python
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY') or 'dev-secret-key-change-in-production'
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Use environment-based paths
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    UPLOAD_FOLDER = os.path.join(DATA_DIR, 'uploads')
    CHROMA_DB_PATH = os.path.join(DATA_DIR, 'chroma_db')
```

3. **Create a Render Disk (Optional - for persistent storage)**
   
   On Render dashboard:
   - Go to your service
   - Click "Disks" tab
   - Add a new disk:
     - **Name**: `study-assistant-data`
     - **Mount Path**: `/opt/render/project/src/data`
     - **Size**: 1GB (or more as needed)

### Step 4: Verify Deployment

1. **Check Logs**
   - In Render dashboard, go to "Logs" tab
   - Look for any errors

2. **Test the API**
   ```bash
   curl https://your-app.onrender.com/
   ```

3. **Test Upload**
   ```bash
   curl -X POST https://your-app.onrender.com/api/upload-text \
     -H "Content-Type: application/json" \
     -d '{"text": "Test content", "source_name": "Test"}'
   ```

### Step 5: Custom Domain (Optional)

1. In Render dashboard, go to "Settings"
2. Scroll to "Custom Domain"
3. Add your domain (e.g., `study.yourdomain.com`)
4. Update DNS records as instructed
5. Render automatically provisions SSL certificate

## 🔧 Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | OpenAI API key for GPT models |
| `ANTHROPIC_API_KEY` | No | Anthropic API key for Claude models |
| `FLASK_SECRET_KEY` | Yes | Secret key for Flask sessions |
| `FLASK_DEBUG` | No | Enable debug mode (development only) |
| `PORT` | No | Port to run on (default: 5000) |

### RAG Configuration

Edit `services/rag_service.py`:

```python
# Embedding model
self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Change to a more powerful model:
# self.embedding_model = SentenceTransformer('all-mpnet-base-v2')
```

Edit `services/document_processor.py`:

```python
# Chunk configuration
DocumentProcessor(
    chunk_size=1000,      # Tokens per chunk
    chunk_overlap=200     # Overlap between chunks
)
```

## 📊 How It Works

### RAG Pipeline

```
1. Document Upload
   └── User uploads PDF/DOCX/TXT

2. Processing
   ├── Extract text
   ├── Split into chunks (1000 tokens)
   └── Add metadata (source, category, subject)

3. Embedding
   ├── Convert chunks to vectors (384 dimensions)
   └── Store in ChromaDB with metadata

4. Query Processing
   ├── User asks question
   ├── Convert query to vector
   └── Find most similar chunks (cosine similarity)

5. Context Building
   ├── Retrieve top 5-10 relevant chunks
   ├── Respect token limits (max 2000 tokens)
   └── Format with source attribution

6. Response Generation
   ├── Send context + query to AI model
   ├── Generate informed response
   └── Return to user
```

### Vector Search

- **Model**: all-MiniLM-L6-v2 (384-dimensional embeddings)
- **Database**: ChromaDB with HNSW index
- **Similarity**: Cosine distance
- **Retrieval**: Top-k most similar chunks

## 🎯 Best Practices

### For Students

1. **Upload Organized Materials**: Tag with categories and subjects
2. **Ask Specific Questions**: More specific = better context retrieval
3. **Review Generated Content**: Always verify AI-generated quizzes and summaries
4. **Combine Tools**: Use summaries → flashcards → quizzes → study plans
5. **Update Regularly**: Keep adding new study materials

### For Developers

1. **Token Management**: Monitor token usage to control API costs
2. **Chunk Size**: Balance context vs. precision (500-1500 tokens optimal)
3. **Caching**: Implement caching for repeated queries
4. **Rate Limiting**: Add rate limits in production
5. **Monitoring**: Track API usage and errors
6. **Backup**: Regular backups of ChromaDB and knowledge base

## 🐛 Troubleshooting

### Common Issues

**"ChromaDB initialization error"**
```bash
# Solution: Clear and recreate database
rm -rf data/chroma_db
mkdir data/chroma_db
python app.py
```

**"Out of memory during document processing"**
```python
# Solution: Reduce chunk size in document_processor.py
DocumentProcessor(chunk_size=500, chunk_overlap=100)
```

**"API rate limit exceeded"**
```python
# Solution: Add rate limiting or caching
# Consider using Redis for caching in production
```

**"No module named 'chromadb'"**
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**"File upload fails on Render"**
```bash
# Solution: Ensure disk is mounted or use temporary storage
# Check UPLOAD_FOLDER path in config
```

## 🔒 Security Considerations

### Production Checklist

- [ ] Use strong `FLASK_SECRET_KEY`
- [ ] Never commit `.env` file
- [ ] Implement rate limiting
- [ ] Add file size limits (default: 16MB)
- [ ] Validate file types before processing
- [ ] Sanitize user inputs
- [ ] Use HTTPS (automatic on Render)
- [ ] Add authentication for multi-user scenarios
- [ ] Monitor API usage and costs
- [ ] Regular security updates

### File Upload Security

```python
# In app.py, already implemented:
ALLOWED_EXTENSIONS = {'pdf', 'txt', 'docx'}
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
```

## 📈 Performance Optimization

### Tips for Better Performance

1. **Use Smaller Embedding Models**: 
   - Current: `all-MiniLM-L6-v2` (fast, 384 dims)
   - Upgrade: `all-mpnet-base-v2` (better quality, 768 dims)

2. **Implement Caching**:
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=100)
   def get_cached_embeddings(text):
       return embedding_model.encode(text)
   ```

3. **Batch Processing**:
   - Process multiple documents at once
   - Use batch embedding generation

4. **Database Optimization**:
   - Regular maintenance of ChromaDB
   - Periodic index rebuilding

5. **API Optimization**:
   - Use streaming for long responses
   - Implement request queuing
   - Add response caching

## 🚀 Future Enhancements

- [ ] **Multi-modal Support**: Handle images, diagrams, equations
- [ ] **Collaborative Features**: Share study materials with classmates
- [ ] **Progress Tracking**: Monitor learning progress and weak areas
- [ ] **Spaced Repetition**: Implement SRS for flashcards
- [ ] **Mobile App**: Native iOS and Android apps
- [ ] **Real-time Collaboration**: Study together in real-time
- [ ] **Export Options**: PDF, Anki, Quizlet formats
- [ ] **LMS Integration**: Connect with Canvas, Moodle, etc.
- [ ] **Voice Input**: Study by speaking
- [ ] **Analytics Dashboard**: Detailed learning analytics

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for GPT models
- Anthropic for Claude models
- ChromaDB for vector database
- Sentence Transformers for embeddings
- Flask community for excellent framework

## 🌟 Star History

If you find this project helpful, please consider giving it a star ⭐

---

**Happy Studying! 📚✨**

Made with ❤️ for students everywhere