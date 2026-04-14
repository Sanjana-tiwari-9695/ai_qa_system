document = """
Diabetes is a chronic disease that affects how your body turns food into energy.
It happens when your body either doesn't make enough insulin or can't use it effectively.
Common symptoms include increased thirst, frequent urination, and fatigue.
Treatment includes diet control, exercise, and medication.
"""

# Split into chunks
chunks = document.split(".")

def retrieve_relevant_chunks(question):
    question = question.lower()
    relevant = []

    for chunk in chunks:
        if any(word in chunk.lower() for word in question.split()):
            relevant.append(chunk)

    return relevant[:2]  # return top matches

def ask_question(question):
    context = retrieve_relevant_chunks(question)

    if not context:
        return "Sorry, I could not find relevant information."

    answer = " ".join(context)
    return answer

# Run loop
while True:
    q = input("Ask a question: ")
    print(ask_question(q))
