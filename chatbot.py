from parser import parse_query

from dynamic_search import search_product




def chatbot_search(user_input):


    filters = parse_query(user_input)


    print("DEBUG FILTERS:",filters)



    results = search_product(filters)



    if filters["recommend"]:


        from recommendation import recommend_products


        results = recommend_products(results)



    return results 