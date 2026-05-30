from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

def run_research_pipeline(topic: str) -> dict:
    state = {}

    print("\n" + "=" * 50)
    print("Step 1 - Search agent is working...")
    print("=" * 50)

    try:
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        state["search_results"] = search_result['messages'][-1].content
        print("\nSearch result:", state['search_results'])
    except Exception as e:
        state["search_results"] = f"[Error in search step: {e}]"
        print(f"\nSearch step failed: {e}")

    print("\n" + "=" * 50)
    print("Step 2 - Reader agent is scraping top resources...")
    print("=" * 50)

    try:
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state.get('search_results', 'N/A')[:800]}"
            )]
        })
        state['scraped_content'] = reader_result['messages'][-1].content
        print("\nScraped content:\n", state['scraped_content'])
    except Exception as e:
        state['scraped_content'] = f"[Error in reader step: {e}]"
        print(f"\nReader step failed: {e}")

    print("\n" + "=" * 50)
    print("Step 3 - Writer is drafting the report...")
    print("=" * 50)

    try:
        research_combined = (
            f"SEARCH RESULTS:\n{state.get('search_results', 'N/A')}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state.get('scraped_content', 'N/A')}"
        )
        state["report"] = writer_chain.invoke({
            "topic": topic,
            "research": research_combined
        })
        print("\nFinal Report\n", state['report'])
    except Exception as e:
        state["report"] = f"[Error in writer step: {e}]"
        print(f"\nWriter step failed: {e}")

    print("\n" + "=" * 50)
    print("Step 4 - Critic is reviewing the report")
    print("=" * 50)

    try:
        state["feedback"] = critic_chain.invoke({
            "report": state.get('report', 'N/A')
        })
        print("\nCritic report\n", state['feedback'])
    except Exception as e:
        state["feedback"] = f"[Error in critic step: {e}]"
        print(f"\nCritic step failed: {e}")

    return state


if __name__ == "__main__":
    topic = input("\nEnter a research topic: ")
    run_research_pipeline(topic)
