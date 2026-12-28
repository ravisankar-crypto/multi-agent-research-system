from pydoc_data.topics import topics

from agents import build_search_agent,build_reader_agent,writer_chain,critic_chain
def build_research_pipeline(topic:str)->dict:
     state={}
     print("\n"+"=" *50)
     print("state 1 is working")
     print("=" *50)
     search_agent=build_search_agent()
     search_result=search_agent.invoke({
       "messages": [
    {
        "role": "user",
        "content": f"Search the web for recent, reliable and detailed information on the topic: {topic}"
    }
]
     })
     state["search_result"]=search_result["messages"][-1].content
     print(f"search result:{state['search_result']}")
     print("\n"+"=" *50)
     print("state 2 is working")
     print("=" *50)
     reader_agent=build_reader_agent()
     reader_result=reader_agent.invoke({
           "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_result'][:800]}"
        )]
     })
     state["reader_result"]=reader_result["messages"][-1].content
     print(f"search result:{state['search_result']}")
     print("\n"+"=" *50) 
     print("state 2 is working")
     print("=" *50)

     research_combined=(
          f"Search Result :\n{state['search_result']}\n\n"
          f"Screaped result :\n{state["reader_result"]}\n\n"
     )
     state["report"]=writer_chain.invoke({
          "topic":topic,
          "research":research_combined
     })
     print(f" the final report:{state['report']}")
     print(f"search result:{state['search_result']}")
     print("\n"+"=" *50)
     print("state 2 is working")
     print("=" *50)
     state["feed_back"]=critic_chain.invoke({
          "report":state['report']
     })
     print(f"feed back : {state['feed_back']}")
     return state

if __name__=="__main__":
     topic=input("enter the popic you want to do research")
     build_research_pipeline(topic)


      

     


