import re

class FAQChatbot:
    def __init__(self, faq_list):
        """
        faq_list: a list of tuples (question, answer)
        """
        self.faq_list = faq_list

    def find_answer(self, user_input):
        # Lowercase and remove punctuation for basic matching
        clean_input = re.sub(r'[\W_]+', ' ', user_input.lower())
        best_match = None
        max_overlap = 0

        for question, answer in self.faq_list:
            # Tokenize both user input and question
            question_tokens = set(re.sub(r'[\W_]+', ' ', question.lower()).split())
            input_tokens = set(clean_input.split())
            overlap = len(question_tokens & input_tokens)
            if overlap > max_overlap:
                max_overlap = overlap
                best_match = answer

        if best_match and max_overlap > 0:
            return best_match
        else:
            return "Sorry, I don't have an answer for that. Please try asking another question."

if __name__ == "__main__":
    # Example FAQ
    faqs = [
        ("What is your return policy?", "Our return policy allows returns within 30 days of purchase."),
        ("How do I reset my password?", "Click on 'Forgot Password' at the login page to reset your password."),
        ("What are your customer support hours?", "Customer support is available from 9am to 5pm, Monday to Friday."),
        ("Where is my order?", "You can track your order status in your account's Orders section."),
    ]

    bot = FAQChatbot(faqs)
    print("Welcome to the FAQ chatbot. Type 'exit' to leave.")
    while True:
        user = input("You: ")
        if user.lower() in ("exit", "quit"):
            print("Chatbot: Goodbye!")
            break
        response = bot.find_answer(user)
        print(f"Chatbot: {response}")