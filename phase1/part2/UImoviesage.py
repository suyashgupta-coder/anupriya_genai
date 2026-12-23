"""MovieSage: paste a raw paragraph about a movie, get structured JSON back."""

from dotenv import load_dotenv

load_dotenv()

from typing import List, Optional

import streamlit as st
from langchain_core.output_parsers.pydantic import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel


class Movie(BaseModel):
    title: str
    release_year: Optional[str] = None
    director: Optional[str] = None
    genre: List[str] = []
    main_cast: List[str] = []
    language: Optional[str] = None
    country: Optional[str] = None
    rating: Optional[str] = None
    runtime: Optional[str] = None
    plot_overview: str
    budget: Optional[str] = None
    box_office_collection: Optional[str] = None


parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are MovieSage, an AI assistant specialized in analyzing movies.

Your task is to take raw, unstructured information about a movie and
transform it into structured JSON data.

Follow these rules:

1. Extract information only from the provided text.
2. Do not invent information.
3. If information is missing, use null or an empty list where appropriate.
4. Generate a clean and concise plot overview.
5. Return the result according to these formatting instructions:

{format_instructions}
""",
        ),
        (
            "human",
            """
Analyze the following raw movie information:

{paragraph}
""",
        ),
    ]
)

EXAMPLE = (
    "Inception is a 2010 science fiction film written and directed by "
    "Christopher Nolan. It stars Leonardo DiCaprio, Joseph Gordon-Levitt and "
    "Elliot Page. A thief who steals secrets through dream-sharing technology "
    "is offered a chance to have his criminal record erased if he can plant an "
    "idea in a target's mind. The English-language film runs 148 minutes, was "
    "made on a budget of $160 million and grossed over $830 million worldwide."
)

st.set_page_config(page_title="MovieSage", page_icon="🎬", layout="wide")


@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


def analyze(paragraph: str) -> Movie:
    final_prompt = prompt.invoke(
        {
            "paragraph": paragraph,
            "format_instructions": parser.get_format_instructions(),
        }
    )
    res = get_model().invoke(final_prompt)
    return parser.parse(res.text)


def use_example():
    st.session_state.paragraph = EXAMPLE


def show(value):
    """Missing fields render as a dash instead of 'None'."""
    return value if value else "—"


st.title("🎬 MovieSage")
st.caption("Paste a raw paragraph about a movie and get clean, structured data.")

with st.form("movie_form"):
    paragraph = st.text_area(
        "Movie paragraph",
        key="paragraph",
        height=200,
        placeholder="Paste anything about a movie: a review, a wiki intro, your own notes...",
    )
    left, right, _ = st.columns([1, 1, 4])
    submitted = left.form_submit_button("Analyze", type="primary")
    right.form_submit_button("Use example", on_click=use_example)

if submitted:
    if not paragraph.strip():
        st.warning("Please enter a paragraph about a movie first.")
    else:
        try:
            with st.spinner("Analyzing..."):
                st.session_state.movie = analyze(paragraph)
        except Exception as error:
            st.session_state.pop("movie", None)
            st.error(f"Could not analyze the paragraph: {error}")

movie: Optional[Movie] = st.session_state.get("movie")

if movie:
    st.divider()
    summary_tab, json_tab = st.tabs(["Summary", "JSON"])

    with summary_tab:
        st.header(movie.title)
        if movie.genre:
            st.markdown(" ".join(f":blue-badge[{g}]" for g in movie.genre))

        cols = st.columns(4)
        cols[0].metric("Release year", show(movie.release_year))
        cols[1].metric("Runtime", show(movie.runtime))
        cols[2].metric("Rating", show(movie.rating))
        cols[3].metric("Language", show(movie.language))

        st.subheader("Plot overview")
        st.write(movie.plot_overview)

        left, right = st.columns(2)
        with left:
            st.subheader("Details")
            st.markdown(
                f"""
- **Director:** {show(movie.director)}
- **Country:** {show(movie.country)}
- **Budget:** {show(movie.budget)}
- **Box office:** {show(movie.box_office_collection)}
"""
            )
        with right:
            st.subheader("Main cast")
            if movie.main_cast:
                st.markdown("\n".join(f"- {actor}" for actor in movie.main_cast))
            else:
                st.write("—")

    with json_tab:
        movie_json = movie.model_dump_json(indent=2)
        st.download_button(
            "Download JSON",
            movie_json,
            file_name=f"{movie.title.lower().replace(' ', '_')}.json",
            mime="application/json",
        )
        st.code(movie_json, language="json")
