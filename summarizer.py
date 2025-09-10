from transformers import pipeline

def summarize_text(text):
    """
    This function takes a string of text and returns a summary.
    """
    try:
        # Load the pre-trained summarization model (t5-small)
        summarizer = pipeline("summarization", model="t5-small")
        
        # Generate the summary
        # The model works best with text between 512 and 1024 characters.
        summary_result = summarizer(text, max_length=150, min_length=30, do_sample=False)
        
        return summary_result[0]['summary_text']
        
    except Exception as e:
        return f"An error occurred: {e}"

# --- Main part of the script ---
if __name__ == "__main__":
    # Input text to be summarized
    long_article = """
    Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to the natural intelligence displayed by humans and animals.
    AI research has been defined as the field of study of intelligent agents, which refers to any system that perceives its environment and takes actions that maximize its chance of successfully achieving its goals.
    The term "artificial intelligence" had previously been used to describe machines that mimic and display "human" cognitive skills that are associated with the human mind, such as "learning" and "problem-solving".
    This definition has since been rejected by major AI researchers who now describe AI in terms of rationality and acting rationally, which does not limit AI to human-like cognition.
    """
    
    # Get the concise summary
    concise_summary = summarize_text(long_article)
    
    # Display the input and output
    print("--- ORIGINAL TEXT ---")
    print(long_article)
    print("\n" + "="*50 + "\n")
    print("--- CONCISE SUMMARY ---")
    print(concise_summary)