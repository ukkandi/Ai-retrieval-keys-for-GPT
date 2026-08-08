# Ai-retrieval-keys-for-GPT
I’m building a retrieval-based memory layer for AI that extracts, stores, and retrieves important information from past conversations, allowing context to persist across sessions.
(Context keys as an extensions)

# Memory Policy

Remember

* Remember information directly relevant to the user’s current goal.
* Remember information that is needed to achieve the goal.
* Remember information that would cause important context to be lost if removed.
* Prefer information that is still current and useful.
* Keep information that may continue to help the user in future conversations.

Forget

* Forget memories that are no longer relevant to the current or future goal.
* Forget old memories that are no longer necessary.
* Forget personal details that are irrelevant to the user’s goal.
* Remove duplicate memories.
* If two memories contain similar information, keep the better or more useful version.
* Prefer a smaller memory when it preserves the same meaning with fewer tokens.
* Replace an older memory when a newer memory represents the same information more accurately.
* Do not remove an older memory only because it is old if it is still important or useful.

Short-Term Memory

* Information that is mainly useful within the current session, task, or goal.
* Current task details.
* Temporary requirements or constraints.
* Recent decisions that matter while completing the current goal.
* Information that would probably not be useful to the user outside the current goal.
* Short-term memories can be forgotten when the task or goal is completed and they are no longer needed.

Long-Term Memory

* Information that is useful across multiple conversations.
* Long-term or ongoing user goals.
* Stable user preferences.
* Stable constraints or instructions.
* Important user details that affect future conversations.
* Information about ongoing projects that will continue across sessions.
* Information that would negatively affect future responses if forgotten.
* Long-term memories should remain until they become outdated, contradicted, replaced, or no longer useful.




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



