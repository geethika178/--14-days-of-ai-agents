from studybuddy.chains import summarise_chain

text = """
Artificial Intelligence is a branch of computer science that
focuses on creating machines capable of performing tasks
that normally require human intelligence.

Machine Learning is a subset of Artificial Intelligence.
It enables computers to learn patterns from data instead
of being explicitly programmed for every task.

Natural Language Processing helps computers understand,
process, and generate human language.

Large Language Models are trained on large amounts of text
and can perform tasks such as answering questions,
summarising documents, and generating content.
"""

summary = summarise_chain.invoke({"text": text})

print("\n--- DOCUMENT SUMMARY ---\n")
print(summary)