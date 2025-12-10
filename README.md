# 🤖 AI Customer Message Processor

An intelligent system that automatically processes customer messages using Hugging Face transformers to classify, analyze sentiment, and generate professional auto-replies.

## 🎯 Features

- **Message Classification**: Categorizes messages into 7 types (Complaint, Refund/Return, Sales Inquiry, etc.)
- **Sentiment Analysis**: Identifies sentiment as Positive, Neutral, or Negative
- **Auto-Reply Generation**: Creates contextually appropriate professional responses
- **Web Interface**: User-friendly Gradio interface
- **Batch Processing**: Handle multiple messages at once

## 📦 Installation

### Step 1: Clone or Create Project Directory

```bash
mkdir customer-message-processor
cd customer-message-processor
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: First-time installation will download ~2GB of model files. Ensure you have:
- Stable internet connection
- At least 5GB free disk space
- Python 3.8 or higher

## 🚀 Usage

### Running the Application

```bash
python main.py
```

The application will:
1. Load all AI models (takes 2-5 minutes on first run)
2. Start a local web server
3. Open in your default browser at `http://localhost:7860`
4. Generate a public shareable link (valid for 72 hours)

### Using the Interface

#### Single Message Tab:
1. Enter or select a sample customer message
2. Click "🚀 Process Message"
3. View classification, sentiment, and generated reply

#### Batch Processing Tab:
1. Enter multiple messages (one per line)
2. Or click "Load All Sample Messages"
3. Click "🚀 Process All Messages"
4. View results for all messages

## 🧪 Testing for Video Demo

### Recommended Test Messages:

1. **Complaint (Negative)**:
   ```
   Your product is terrible! It broke after just one day. I want my money back immediately!
   ```

2. **Sales Inquiry (Positive)**:
   ```
   Hi, I'm interested in learning more about your premium subscription plans. What features are included?
   ```

3. **Delivery Question (Neutral)**:
   ```
   Where is my order? I ordered it 2 weeks ago and still haven't received it.
   ```

4. **Technical Issue (Negative)**:
   ```
   I can't log into my account. Keep getting an error message saying 'invalid credentials'.
   ```

5. **General Query (Positive)**:
   ```
   Just wanted to say thank you for the excellent customer service! Really appreciate it.
   ```

## 🎥 Recording Your Demo Video

### What to Show:

1. **Introduction** (10 seconds):
   - Show the application interface
   - Mention it's built with Hugging Face

2. **Single Message Demo** (30-45 seconds):
   - Input 2-3 different messages
   - Show the processing
   - Display: Category, Sentiment, and Auto-Reply for each

3. **Batch Processing Demo** (30-45 seconds):
   - Load multiple sample messages
   - Process them all at once
   - Scroll through results

4. **Different Categories & Sentiments** (30 seconds):
   - Show variety: Complaint, Sales, Delivery, etc.
   - Show different sentiments: Positive, Negative, Neutral

### Recording Tips:

- Use **OBS Studio** (free) or **Loom** for screen recording
- Record in 1080p for clarity
- Keep video 2-3 minutes total
- Speak clearly while demonstrating
- Show the terminal/console with model loading (optional)

### What to Say:

```
"This is my AI Customer Message Processor built with Hugging Face transformers.
It takes customer messages as input, classifies them into categories,
analyzes sentiment, and generates professional auto-replies.

Let me demonstrate with a complaint message... [enter message]
As you can see, it correctly identified this as a Complaint with Negative sentiment,
and generated an appropriate apologetic response.

Now let me show batch processing with multiple messages... [demonstrate]
The system processes all messages and provides complete analysis for each."
```

## 🏗️ System Architecture

```
┌─────────────────┐
│  User Input     │
│  (Message)      │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────┐
│   Message Processor             │
├─────────────────────────────────┤
│  1. Classification Model        │
│     (BART Zero-Shot)            │
│                                 │
│  2. Sentiment Analysis Model    │
│     (DistilBERT)                │
│                                 │
│  3. Reply Generation Model      │
│     (FLAN-T5)                   │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Output                         │
│  • Category                     │
│  • Sentiment                    │
│  • Auto-Reply                   │
└─────────────────────────────────┘
```

## 🤖 Models Used

| Task | Model | Size |
|------|-------|------|
| **Sentiment** | distilbert-base-uncased-finetuned-sst-2-english | ~250MB |
| **Classification** | facebook/bart-large-mnli | ~1.5GB |
| **Reply Generation** | google/flan-t5-base | ~900MB |

## 📊 Categories

1. Complaint
2. Refund/Return
3. Sales Inquiry
4. Delivery Question
5. Account/Technical Issue
6. General Query
7. Spam

## 🔧 Troubleshooting

### Models Not Loading:
```bash
# Clear Hugging Face cache and retry
rm -rf ~/.cache/huggingface/
python main.py
```

### Out of Memory Error:
- Close other applications
- Use smaller batch sizes
- Consider using a machine with more RAM

### Port Already in Use:
```bash
# Change port in main.py
demo.launch(server_port=7861)  # Use different port
```

## 📝 Code Structure

```
customer-message-processor/
│
├── requirements.txt          # Dependencies
├── main.py                   # Gradio interface & launcher
├── message_processor.py      # Core AI logic
├── sample_messages.txt       # Test messages
└── README.md                 # This file
```

## 🎓 Learning Resources

- [Hugging Face Documentation](https://huggingface.co/docs)
- [Transformers Library](https://huggingface.co/docs/transformers)
- [Gradio Documentation](https://gradio.app/docs)

## ✅ Deliverable Checklist

- [x] Classification into 7 categories
- [x] Sentiment analysis (Positive/Neutral/Negative)
- [x] Professional auto-reply generation
- [x] Visual interface for demonstration
- [x] Sample messages for testing
- [x] Clear display of inputs and outputs
- [ ] Record video demonstration

## 📹 Video Demo Requirements Met

✅ Input messages clearly visible
✅ System processing demonstrated
✅ Final outputs displayed:
   - Category
   - Sentiment
   - Auto-reply

## 🤝 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review Hugging Face model documentation
3. Ensure all dependencies are installed correctly

---

**Built with ❤️ using Hugging Face Transformers**