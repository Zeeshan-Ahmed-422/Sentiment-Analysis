import gradio as gr
from message_processor import MessageProcessor
import time

# Initialize the processor
processor = MessageProcessor()

# Sample messages for testing
SAMPLE_MESSAGES = [
    "Your product is terrible! It broke after just one day. I want my money back immediately!",
    "Hi, I'm interested in learning more about your premium subscription plans. What features are included?",
    "Where is my order? I ordered it 2 weeks ago and still haven't received it.",
    "I can't log into my account. Keep getting an error message saying 'invalid credentials' even though my password is correct.",
    "Just wanted to say thank you for the excellent customer service! Really appreciate it.",
    "Can you help me process a return for order #12345? The item doesn't fit.",
    "CLICK HERE FOR FREE MONEY!!! Limited time offer!!!",
    "What are your business hours?"
]

def process_single_message(message):
    """Process a single message and return formatted output"""
    if not message or len(message.strip()) == 0:
        return "Please enter a message to process."
    
    result = processor.process_message(message)
    
    if result:
        output = f"""
📩 **INPUT MESSAGE:**
{result['message']}

📊 **ANALYSIS RESULTS:**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏷️ **Category:** {result['category']}

💭 **Sentiment:** {result['sentiment']}

✉️ **Auto-Reply:**
{result['reply']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        return output
    else:
        return "Error processing message."

def process_batch_messages(messages_text):
    """Process multiple messages at once"""
    messages = [msg.strip() for msg in messages_text.split('\n') if msg.strip()]
    
    if not messages:
        return "Please enter at least one message (one per line)."
    
    results = []
    for i, message in enumerate(messages, 1):
        result = processor.process_message(message)
        if result:
            output = f"""
{'='*60}
MESSAGE {i}
{'='*60}

📩 **INPUT:** {result['message']}

🏷️ **CATEGORY:** {result['category']}
💭 **SENTIMENT:** {result['sentiment']}

✉️ **AUTO-REPLY:**
{result['reply']}

"""
            results.append(output)
    
    return '\n'.join(results)

# Gradio interface
with gr.Blocks(title="AI Customer Message Processor", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🤖 AI Customer Message Processor
    ### Powered by Hugging Face Transformers
    
    This system automatically:
    - 🏷️ **Classifies** messages into categories
    - 💭 **Analyzes** sentiment (Positive/Neutral/Negative)
    - ✉️ **Generates** professional auto-replies
    """)
    
    with gr.Tab("Single Message"):
        gr.Markdown("### Process One Message at a Time")
        
        with gr.Row():
            with gr.Column(scale=2):
                input_message = gr.Textbox(
                    label="Customer Message",
                    placeholder="Enter customer message here...",
                    lines=4
                )
                process_btn = gr.Button("🚀 Process Message", variant="primary", size="lg")
            
            with gr.Column(scale=1):
                gr.Markdown("#### Quick Test Samples")
                for msg in SAMPLE_MESSAGES[:4]:
                    gr.Button(msg[:50] + "...", size="sm").click(
                        fn=lambda x=msg: x,
                        outputs=input_message
                    )
        
        # Remove show_copy_button (not supported in Gradio 6.x)
        output_single = gr.Textbox(
            label="Analysis Results",
            lines=12
        )
        
        process_btn.click(
            fn=process_single_message,
            inputs=input_message,
            outputs=output_single
        )
        
        gr.Markdown("---")
        gr.Markdown("### More Sample Messages")
        sample_buttons_row = gr.Row()
        with sample_buttons_row:
            for i, msg in enumerate(SAMPLE_MESSAGES[4:]):
                gr.Button(msg[:40] + "...", size="sm").click(
                    fn=lambda x=msg: x,
                    outputs=input_message
                )
    
    with gr.Tab("Batch Processing"):
        gr.Markdown("### Process Multiple Messages")
        gr.Markdown("Enter multiple messages (one per line)")
        
        batch_input = gr.Textbox(
            label="Customer Messages (one per line)",
            placeholder="Enter multiple messages, one per line...",
            lines=8
        )
        
        load_samples_btn = gr.Button("📝 Load All Sample Messages", variant="secondary")
        process_batch_btn = gr.Button("🚀 Process All Messages", variant="primary", size="lg")
        
        batch_output = gr.Textbox(
            label="Batch Results",
            lines=20
        )
        
        load_samples_btn.click(
            fn=lambda: '\n'.join(SAMPLE_MESSAGES),
            outputs=batch_input
        )
        
        process_batch_btn.click(
            fn=process_batch_messages,
            inputs=batch_input,
            outputs=batch_output
        )
    
    with gr.Tab("About"):
        gr.Markdown("""
        ## 📋 System Information
        
        ### Models Used:
        1. **Sentiment Analysis**: `distilbert-base-uncased-finetuned-sst-2-english`
        2. **Classification**: `facebook/bart-large-mnli` (Zero-shot)
        3. **Reply Generation**: `google/flan-t5-base`
        
        ### Categories:
        - Complaint
        - Refund/Return
        - Sales Inquiry
        - Delivery Question
        - Account/Technical Issue
        - General Query
        - Spam
        
        ### Sentiment Labels:
        - Positive
        - Neutral
        - Negative
        
        ### Features:
        ✅ Real-time message processing
        ✅ Multi-model AI pipeline
        ✅ Automatic reply generation
        ✅ Batch processing support
        ✅ Sample messages for testing
        
        ---
        **Created for AI Engineer Selection Task**
        """)

# Launch the interface
if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 Starting AI Customer Message Processor")
    print("="*60)
    print("\nInitializing models... Please wait...")
    
    demo.launch(
        share=True,
        server_name="0.0.0.0",
        server_port=7860
    )
