import ollama

class Memory:

    def __init__(self, conversation=None, llm=None):
        self.raw_conversation = conversation or []
        self.short_term = []
        self.long_term = []
        self.llm = llm

    def add_text(self, role, text):
        self.raw_conversations.append(text)

    def extract_chunks(self, role, text ):
        prompt = f""" 
        Extract important memory chunks from this message/
        Role: {role}
        Text: {text}
        """
        response = ollama.chat(
            model = "llama3.2",
            messages=[
                {"role": "user", "content":prompt}
            ]
        )

        return response['message']['content']

#==========================Test code=============================

memory = Memory()

sample_history = [ 
    {"role": "user", "text": "My name is Uday and I prefer short answers."},
    {"role": "user", "text": "I am building a memory system for an AI project."} 
    ]

for message in sample_history:
    print(memory.extract_chunks(message["role"], message["text"]))