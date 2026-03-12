import wikipedia

def get_context(question):

    contexts = []

    try:
        results = wikipedia.search(question)

        for title in results[:3]:

            try:
                page = wikipedia.page(title)

                summary = page.summary.split(".")[0:2]

                contexts.append(". ".join(summary))

            except:
                pass

    except:
        pass

    if not contexts:
        contexts.append("No context found")

    return contexts