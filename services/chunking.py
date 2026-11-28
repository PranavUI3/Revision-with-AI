def make_chunks(snippets, words_per_chunk=150):

    chunks = []

    current_text = []
    word_count = 0
    chunk_start = 0

    for snippet in snippets:

        if not current_text:
            chunk_start = snippet["start"]

        current_text.append(snippet["text"])

        word_count += len(
            snippet["text"].split()
        )

        if word_count >= words_per_chunk:

            chunks.append({
                "text": " ".join(current_text),
                "start": int(chunk_start)
            })

            current_text = []
            word_count = 0

    if current_text:

        chunks.append({
            "text": " ".join(current_text),
            "start": int(chunk_start)
        })

    return chunks