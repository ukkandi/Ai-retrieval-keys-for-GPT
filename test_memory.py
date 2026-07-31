import Memory

def test_deterministic_chunking():
    memory = Memory.Memory()

    chunks = memory.deterministic_chunking("user", "My name is Uday. I prefer short answers")

    assert chunks == [
        {
            "role": "user",
            "text": "My name is Uday"
        },
        {
            "role": "user",
            "text": "I prefer short answers"
        }
    ]

def test_package4chunking():
    memory = Memory.Memory()

    raw_conversation = [
        {
            "role": "user",
            "text": "My name is Uday. I prefer short answers."
        },
        {
            "role": "assistant",
            "text": "I understand. I will keep my answers short."
        }
    ]

    chunks = memory.package4chunking(raw_conversation)

    assert chunks == [
        {
            "role": "user",
            "text": "My name is Uday"
        },
        {
            "role": "user",
            "text": "I prefer short answers"
        },
        {
            "role": "assistant",
            "text": "I understand"
        },
        {
            "role": "assistant",
            "text": "I will keep my answers short"
        }
    ]


def test_filter_memories():
    memory =Memory.Memory()

    categorized_memories = [
        {
            "category": "Identity",
            "importance": 8,
            "extracted_memory": "User's name is Uday"
        },
        {
            "category": "Temporary",
            "importance": 2,
            "extracted_memory": "User is eating lunch"
        },
        {
            "category": "Ignore",
            "importance": 7,
            "extracted_memory": "Unimportant message"
        },
        {
            "category": "Goal",
            "importance": 6,
            "extracted_memory": "User is building an AI memory system"
        }
    ]

    filtered = memory.filter_memories(categorized_memories)

    assert filtered == [
        {
            "category": "Identity",
            "importance": 8,
            "extracted_memory": "User's name is Uday"
        },
        {
            "category": "Goal",
            "importance": 6,
            "extracted_memory": "User is building an AI memory system"
        }
    ]

    