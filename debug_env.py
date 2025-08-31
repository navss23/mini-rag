import os
import gradio as gr

def debug_environment():
    """Debug function to check environment variables"""
    result = []
    result.append("=== Environment Variables Debug ===")
    
    # Check specific API keys
    api_keys = ['OPENAI_API_KEY', 'PINECONE_API_KEY', 'COHERE_API_KEY', 'GROQ_API_KEY']
    for key in api_keys:
        value = os.getenv(key)
        if value:
            result.append(f"✅ {key}: SET ({len(value)} chars, starts with {value[:7]}...)")
        else:
            result.append(f"❌ {key}: NOT SET")
    
    # Check all environment variables
    result.append("\n=== All Environment Variables ===")
    for key, value in sorted(os.environ.items()):
        if 'API' in key or 'KEY' in key or 'SECRET' in key:
            if value:
                result.append(f"{key}: {'*' * min(len(value), 8)}...")
            else:
                result.append(f"{key}: EMPTY")
    
    # Check if we can import and initialize clients
    result.append("\n=== Client Initialization Test ===")
    try:
        from openai import OpenAI
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            client = OpenAI(api_key=openai_key)
            result.append("✅ OpenAI client created successfully")
        else:
            result.append("❌ Cannot create OpenAI client - no API key")
    except Exception as e:
        result.append(f"❌ OpenAI client error: {e}")
    
    return "\n".join(result)

# Create a simple Gradio interface for debugging
def create_debug_ui():
    with gr.Blocks(title="Environment Debug") as demo:
        gr.Markdown("## Environment Variables Debug")
        debug_btn = gr.Button("Check Environment")
        output = gr.Textbox(label="Debug Output", lines=20)
        debug_btn.click(debug_environment, outputs=output)
    return demo

if __name__ == "__main__":
    demo = create_debug_ui()
    demo.launch()
