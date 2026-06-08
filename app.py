import streamlit as st
from google.api_core.client_options import ClientOptions
from google.cloud import discoveryengine_v1 as discoveryengine

# Your original hardcoded variables
project_id = "project-4-workndemos"
location = "global"
engine_id = "viresh-engineering-app_1779273678265"

st.title("Simple Discovery Engine Search")

# Basic text input
search_query = st.text_input("Enter your search query:")

# Search button triggers the backend
if st.button("Search"):
    if not search_query:
        st.warning("Please enter a query first.")
    else:
        # Simple loading spinner
        with st.spinner("Fetching results..."):
            
            # Setup client
            client_options = ClientOptions(api_endpoint=f"{location}-discoveryengine.googleapis.com") if location != "global" else None
            client = discoveryengine.SearchServiceClient(client_options=client_options)
            serving_config = f"projects/{project_id}/locations/{location}/collections/default_collection/engines/{engine_id}/servingConfigs/default_config"
            
            # Setup request matching your working script
            content_search_spec = discoveryengine.SearchRequest.ContentSearchSpec(
                snippet_spec=discoveryengine.SearchRequest.ContentSearchSpec.SnippetSpec(return_snippet=True),
                summary_spec=discoveryengine.SearchRequest.ContentSearchSpec.SummarySpec(
                    summary_result_count=5,
                    include_citations=True,
                    ignore_adversarial_query=True,
                    ignore_non_summary_seeking_query=True,
                    model_spec=discoveryengine.SearchRequest.ContentSearchSpec.SummarySpec.ModelSpec(version="stable"),
                ),
            )

            request = discoveryengine.SearchRequest(
                serving_config=serving_config,
                query=search_query,
                page_size=10,
                content_search_spec=content_search_spec,
            )

            # Execute and display
            try:
                page_result = client.search(request)
                
                # Loop through and print the raw response directly to the UI
                for idx, response in enumerate(page_result):
                    st.write(f"### Result {idx + 1}")
                    st.json(response.__class__.to_dict(response))
                    st.divider()
                    
            except Exception as e:
                st.error(f"Search failed: {e}")