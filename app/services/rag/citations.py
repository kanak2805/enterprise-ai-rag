def extract_sources(chunks):

    citations = []

    for chunk in chunks:

        citations.append(

            {
                "source":
                chunk.metadata.get(
                    "source"
                ),

                "page":
                chunk.metadata.get(
                    "page"
                )
            }
        )

    return citations