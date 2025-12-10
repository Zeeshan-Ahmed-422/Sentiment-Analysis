from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch

class MessageProcessor:
    def __init__(self):
        """Initialize all models for classification, sentiment, and reply generation"""
        print("Loading models... This may take a few minutes on first run.")
        
        # Sentiment Analysis Model
        print("Loading sentiment model...")
        self.sentiment_analyzer = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
        
        # Text Classification Model (Zero-shot for categories)
        print("Loading classification model...")
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )
        
        # Text Generation Model for auto-replies
        print("Loading reply generation model...")
        self.reply_generator = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        )
        
        # Define categories
        self.categories = [
            "Complaint",
            "Refund/Return",
            "Sales Inquiry",
            "Delivery Question",
            "Account/Technical Issue",
            "General Query",
            "Spam"
        ]
        
        print("All models loaded successfully!")
    
    def classify_message(self, message):
        """Classify message into one of the predefined categories"""
        result = self.classifier(
            message,
            candidate_labels=self.categories,
            multi_label=False
        )
        return result['labels'][0]  # Return top category
    
    def analyze_sentiment(self, message):
        """Analyze sentiment of the message"""
        result = self.sentiment_analyzer(message)[0]
        label = result['label']
        
        # Map to our sentiment labels
        if label == "POSITIVE":
            return "Positive"
        elif label == "NEGATIVE":
            return "Negative"
        else:
            return "Neutral"
    
    def generate_reply(self, message, category, sentiment):
        """Generate an appropriate auto-reply based on message, category, and sentiment"""
        
        # Create a prompt for the model
        prompt = f"""Write a short professional customer service reply to this message.
Category: {category}
Sentiment: {sentiment}
Message: {message}

Reply:"""
        
        try:
            # Generate reply
            reply = self.reply_generator(
                prompt,
                max_length=100,
                min_length=20,
                do_sample=True,
                temperature=0.7
            )[0]['generated_text']
            
            # Fallback to template-based replies if generation fails
            if len(reply.strip()) < 10:
                reply = self._get_template_reply(category, sentiment)
            
            return reply.strip()
        except:
            # Use template-based reply as fallback
            return self._get_template_reply(category, sentiment)
    
    def _get_template_reply(self, category, sentiment):
        """Fallback template-based replies"""
        replies = {
            "Complaint": {
                "Positive": "Thank you for bringing this to our attention. We appreciate your feedback and are working to resolve this issue promptly.",
                "Neutral": "We apologize for any inconvenience. Our team is investigating this matter and will get back to you within 24 hours.",
                "Negative": "We sincerely apologize for your experience. This is not the service we strive to provide. A supervisor will contact you shortly to resolve this issue."
            },
            "Refund/Return": {
                "Positive": "Thank you for your return request. We've initiated the process and you should receive your refund within 5-7 business days.",
                "Neutral": "We've received your refund/return request. Our team will review it and send you instructions within 24 hours.",
                "Negative": "We apologize for any issues with your order. We'll process your refund/return immediately and ensure a smooth experience."
            },
            "Sales Inquiry": {
                "Positive": "Thank you for your interest! We're excited to help you. A sales representative will contact you shortly with more information.",
                "Neutral": "Thank you for reaching out. We'd be happy to provide more details about our products/services. What specific information can we help you with?",
                "Negative": "We apologize if you haven't received the information you need. Let us connect you with a sales specialist who can assist you immediately."
            },
            "Delivery Question": {
                "Positive": "Thank you for checking on your order! We'll provide you with the latest tracking information right away.",
                "Neutral": "We're looking into your delivery status now. You should receive an update with tracking details within the hour.",
                "Negative": "We sincerely apologize for the delivery delay. We're prioritizing your shipment and will provide immediate updates on its status."
            },
            "Account/Technical Issue": {
                "Positive": "Thank you for reporting this. Our technical team is on it and will resolve your account issue shortly.",
                "Neutral": "We've received your technical support request. Our team will investigate and respond with a solution within 24 hours.",
                "Negative": "We apologize for the technical difficulties you're experiencing. Our support team will prioritize your issue and contact you immediately."
            },
            "General Query": {
                "Positive": "Thank you for contacting us! We're here to help. How can we assist you today?",
                "Neutral": "Thank you for reaching out. We're happy to answer any questions you may have. Please provide more details so we can assist you better.",
                "Negative": "We apologize if you're having difficulty. We're here to help and want to ensure you have a positive experience. What can we do for you?"
            },
            "Spam": {
                "Positive": "Thank you for your message. If you have a legitimate inquiry, please contact our support team directly.",
                "Neutral": "This message has been flagged for review. If you believe this is an error, please contact our support team.",
                "Negative": "This message appears to be spam. If you have a genuine concern, please reach out through our official support channels."
            }
        }
        
        return replies.get(category, {}).get(sentiment, "Thank you for contacting us. Our team will review your message and respond shortly.")
    
    def process_message(self, message):
        """Process a single message and return all outputs"""
        if not message or len(message.strip()) == 0:
            return None
        
        print(f"\nProcessing: {message[:50]}...")
        
        # Get category
        category = self.classify_message(message)
        print(f"Category: {category}")
        
        # Get sentiment
        sentiment = self.analyze_sentiment(message)
        print(f"Sentiment: {sentiment}")
        
        # Generate reply
        reply = self.generate_reply(message, category, sentiment)
        print(f"Reply generated")
        
        return {
            "message": message,
            "category": category,
            "sentiment": sentiment,
            "reply": reply
        }