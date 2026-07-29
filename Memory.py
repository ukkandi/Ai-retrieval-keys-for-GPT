import json
import ollama

class Memory:

    def __init__(self, conversation=None, llm=None):
        self.raw_conversation = conversation or []
        self.llm = llm
        self.extracted_memories = []

    #adding all the messages into one big pile 
    def add_text(self, role, text):
        self.raw_conversation.append({"role": role, "text": text})
        return self.raw_conversation

    def package4chunking (self, raw_conversation):
        all_chunks = []

        for raw_memory in raw_conversation:
            chunks = self.deterministic_chunking(raw_memory["role"], raw_memory["text"])

            all_chunks.extend(chunks)

        return all_chunks

    def deterministic_chunking(self, role, text):
        # spliting at periods to make a list of sentences
        chunks = text.split('.')
        #chunks without white spaces
        cleaned_chunks = []
    
            #traversing thru chunks to find whitespace
        for chunk in chunks:
            cleaned_chunk = chunk.strip()

              #if cleaned chunk is not empty, add the chunk to the cleaned_chunks list
            if cleaned_chunk !='':
                cleaned_chunks.append({
                    'role' : role,
                    'text' : cleaned_chunk
                })

        return cleaned_chunks

    def categorize_chunks(self, cleaned_chunks):
        categorized_memories = []

        for chunk in cleaned_chunks:
            role = chunk['role']
            text = chunk['text']

            prompt = f'''
            Extract zero or more memories from the text. Return each memory separately.

                Categorize the following conversation.
                Identity:
                Who the user is or stable personal information.

                Instruction:
                Something the assistant is directly told to do.

                Preference:
                Something the user generally likes or dislikes.

                Constraint:
                A limitation or requirement affecting the response.

                Goal:
                Something the user is trying to accomplish.

                Background:
                Context about the user's situation, experience or project.

                Emotion:
                A current emotional state.

                Temporary:
                Information that is only relevant for a short period.

                Ignore:
                Information that should not become memory.                   
                
                Role: {role}
                Text: {text}

                return:
                - Category
                - Importance

                - Extracted Memory

                Return a list of memory records.
                    Each record must contain:
                    - category
                    - importance
                        0-2: Not useful beyond the current message
                        3-4: Possibly useful during the current conversation
                        5-6: Useful for the current project or task
                        7-8: Likely useful across future conversations
                        9-10: Essential identity, instruction or long-term constraint
                    - extracted_memory

                        Return exactly this JSON structure:

                        {{
                            "memories": [
                                {{
                                    "category": "Identity",
                                    "importance": 8,
                                    "extracted_memory": "User's name is Uday"
                                }}
                            ]
                        }}

                        If there are no memories, return:

                        {{
                            "memories": []
                        }}

            '''

            response = ollama.chat(
                model = "llama3.2",
                messages=[{'role':'user', "content": prompt}], format="json"
            )

            #this is still text
            json_text = response["message"]["content"]

            #convert the json text into a python dictionary
            data = json.loads(json_text)

            # add each memory dictionary to the list
            categorized_memories.extend(data.get("memories", []))

        return categorized_memories

    def filter_memories(self, categorized_memories):
        for memory in categorized_memories:
            importance = int(memory.get("importance", 0))
            category = memory.get("category", "Ignore")

            if importance < 3:
                continue
            if category.lower() == "ignore":
                continue

            else:
                self.extracted_memories.append(memory)

        return self.extracted_memories
                    

#==========================Test code=============================

memory = Memory()

sample_history = [ 
    {"role": "user", "text": "My name is Uday and I prefer short answers."},
    {"role": "user", "text": "I am building a memory system for an AI project."} 
    ]

for message in sample_history:
    print(memory.deterministic_chunking(message["role"], message["text"]))