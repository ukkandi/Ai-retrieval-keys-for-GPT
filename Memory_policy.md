# Memory Policy

The memory system should preserve only information that improves future assistance. It should avoid storing information simply because it appeared in a conversation.

Memory should primarily be extracted from **user messages**. Assistant-generated information should not become user memory unless the user explicitly confirms or adopts it.

## Remember

* Remember information that is relevant to the user’s current goal, task, or situation.
* Remember information that is needed to continue or complete an active goal.
* Remember information whose removal would cause important context to be lost.
* Prefer information that is current, accurate, and useful.
* Keep information that is likely to improve future responses.
* Store the smallest useful version of a memory that preserves its meaning.
* Separate distinct facts into separate memories when they may have different usefulness or lifetimes.
* Do not treat recurrence alone as proof that something belongs in Long-Term Memory.

## Forget

* Forget information that is no longer useful to the current or future goals.
* Forget temporary details after the task or situation they support has ended.
* Forget personal details that do not improve the user's experience or help accomplish a goal.
* Forget incidental details such as dates, prices, stores, locations, or one-time events when they have no continuing relevance.
* Remove duplicate memories.
* When two memories contain the same meaning, keep the more useful, accurate, or compact version.
* Prefer a smaller memory when it preserves the same useful meaning with fewer tokens.
* Replace an older memory when newer information represents the same fact more accurately.
* Remove memories that have been contradicted or clearly become outdated.
* Do not forget information solely because it is old if it remains useful.

## Short-Term Memory

Short-Term Memory contains information that is useful mainly within the current conversation, task, project, or active goal.

Examples include:

* Current task details.
* Current questions or information requests.
* Temporary requirements or constraints.
* Decisions needed to complete an active task.
* Current purchase or travel plans.
* Information the user is considering but has not committed to.
* Experiments or behaviors that have not yet become stable preferences.
* Recurring habits that are useful to the current goal but do not have clear value outside that goal.
* Specific tools, products, routines, or techniques that matter mainly within the current context.

Short-Term Memory should remain available while it helps accomplish the active goal.

It can be forgotten when:

* The task or goal is completed.
* The information is no longer relevant.
* A newer memory replaces it.
* It becomes clear that it has little future value.

A Short-Term Memory may later become Long-Term if later conversations show that it represents an ongoing goal, stable preference, important constraint, or broadly useful user trait.

## Long-Term Memory

Long-Term Memory contains information that is expected to remain useful across multiple conversations, sessions, or goals.

Examples include:

* Clearly established ongoing or long-term goals.
* Stable user preferences.
* Stable instructions about how the user wants assistance.
* Important constraints that repeatedly affect decisions.
* Durable background information that improves future responses.
* Ongoing projects that continue across multiple sessions.
* General interests that clearly influence future recommendations or decisions.
* Important information whose loss would noticeably reduce the quality or continuity of future assistance.

A memory should not become Long-Term simply because:

* The user mentioned it more than once.
* The behavior happens regularly.
* The user has been doing something for a long time.
* The information could theoretically be useful someday.

Recurring information should become Long-Term only when it also has **clear continuing value beyond the immediate goal or represents a stable user preference, goal, constraint, or important trait**.

Long-Term memories should remain until they:

* Become outdated.
* Are contradicted by newer information.
* Are replaced by a more accurate or useful memory.
* Stop being relevant to the user.
* Can be consolidated into a smaller and more useful representation.

## Memory Promotion and Consolidation

Memories are allowed to change over time.

A Short-Term Memory can be promoted to Long-Term when later evidence shows that it is stable and broadly useful.

Several related memories can be consolidated into a more useful general memory.

For example:

* "User listens to several news podcasts."
* "User listens to The Daily almost every day."
* "User follows current-events discussions."

may eventually support a more useful memory:

* "User values staying informed about current events."

The system should prefer the consolidated memory when it preserves the useful meaning while reducing unnecessary details.

## Decision Rule

When deciding how to classify a memory, ask:

1. **Is it useful?**
   Would remembering this improve the current or a future response?

2. **How long is it useful?**
   Is its value limited to the current task or likely to continue across conversations?

3. **Is it stable?**
   Is this an established goal, preference, constraint, or trait, or is the user still considering or experimenting with it?

4. **Does it have value beyond the current goal?**
   Recurring information that matters only to one active task can remain Short-Term.

5. **What would happen if it were forgotten?**
   If forgetting it would meaningfully reduce future response quality or continuity, it is a stronger candidate for Long-Term Memory.

The goal is not to remember as much as possible. The goal is to retain the **smallest amount of information that provides the greatest useful continuity**.
