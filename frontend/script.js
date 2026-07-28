async function searchProducts(){



let query=document.getElementById("query").value;



let response=await fetch(

"http://127.0.0.1:8000/search",

{


method:"POST",


headers:{


"Content-Type":"application/json"


},


body:JSON.stringify({

query:query

})


}

);



let data=await response.json();



let output=document.getElementById("results");



output.innerHTML="";



data.results.forEach(product=>{


output.innerHTML += `


<div class="card">


<h2>${product.name}</h2>


<p>Brand: ${product.brand}</p>


<p>Price: $${product.price}</p>


<p>Rating: ⭐ ${product.rating}</p>


<p>Stock: ${product.stock}</p>


</div>


`;


});


}