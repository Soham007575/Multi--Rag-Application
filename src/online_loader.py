
from langchain_community.document_loaders import (
    WebBaseLoader,
    WikipediaLoader,
    ArxivLoader,
    SitemapLoader,
    YoutubeLoader,
)

# 1. Website Loader
def load_website(url: str):

    loader = WebBaseLoader(
        web_paths=(url,)
    )

    return loader.load()


# 2. Wikipedia Loader
def load_wikipedia(query: str):

    loader = WikipediaLoader(
        query=query,
        load_max_docs=2,
        lang="en"
    )

    return loader.load()


# 3. Arxiv Loader
def load_arxiv(query: str):

    loader = ArxivLoader(
        query=query,
        load_max_docs=2
    )

    return loader.load()


# 4. YouTube Loader
def load_youtube(url: str):

    loader = YoutubeLoader.from_youtube_url(
        url,
        add_video_info=False,
        language=["en","hi","mr"]  
    )

    return loader.load()


# 5. Sitemap Loader
def load_sitemap(url: str):

    loader = SitemapLoader(
        web_path=url
    )

    return loader.load()

def add_online_metadata(documents, source_type, source):
    for doc in documents:
        doc.metadata.update({
            "source_type": "online",
            "loader_type": source_type,
            "source_input": source,
        })

    return documents