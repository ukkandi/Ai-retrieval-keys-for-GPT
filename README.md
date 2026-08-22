# Ai-retrieval-keys-for-GPT
I’m building a retrieval-based memory layer for AI that extracts, stores, and retrieves important information from past conversations, allowing context to persist across sessions thru easy upload without the need of repetition.
(Context keys as an extensions)






# Version1
Store -> label -> Rank -> Prune -> Generalize

1.  I need to create the memory class, which stores each input in the conversation from the user (query)
2.  Chunking data into smaller pieces of info
3.  I would need to take the query and categorize the informaiton within it with labels (LLM).
  - Indentity
  - Instruction
  - Preference
  - Constraint
  - Background
  - Emotion
  - Etc

4.  Ranking chunks of data based on relevance
    - Deciding if this imfortaiton is important. With what metrics?
      - Recency
      - Redundency
      - Close match to the goal (VectorDB)
5.  Prune data that is irrelevant and redudndant for the progression of the conversation
    - What kind of information is this?
    - Is this redundant in meaning, even if the wording is different? Keep the newer one
    - Does this matter for the user’s larger goal? if not compress it
    - Would removing this lose important context? if not remove it
6.  keep the short term memory more concrete and past informaiton more generalized but protect orginal meaning



