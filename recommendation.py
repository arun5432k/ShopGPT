def recommend_products(products):


    scored=[]



    for product in products:


        rating=product[6]

        stock=product[7]

        price=product[5]



        score=0



        score += rating*5



        if stock>0:

            score+=2



        if price<100:

            score+=3



        elif price<500:

            score+=2



        scored.append(

            (

            score,

            product

            )

        )




    scored.sort(

        reverse=True,

        key=lambda x:x[0]

    )




    return [

        item[1]

        for item in scored

    ]