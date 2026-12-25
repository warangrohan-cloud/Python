# Day 7 findings

Name: Rohan Warang
Mentor: Akash Kamble

## Part 1: Requests and responses

| #   | Method | URL                           | Status code | What came back (one line) |
| --- | ------ | ----------------------------- | ----------- | ------------------------- |
| 1   | GET    | `/products`                   | 200         | Successful Response       |
| 2   | GET    | `/products?category=fashion`  | 200         | Successful Response       |
| 3   | GET    | `/products/P103`              | 200         | Successful Response       |
| 4   | GET    | `/products/p103`              | 200         | Successful Response       |
| 5   | GET    | `/products/P999`              | 404         | Error: Not Found          |
| 6   | GET    | `/price-table/P103?qty=3`     | 200         | Successful Response       |
| 7   | GET    | `/price-table/P103?qty=three` | 422         | Invalid Input (str)       |
| 8   | POST   | `/products/P106`              | 201         | Successful Response       |
| 9   | POST   | `/products/P106` (again)      | 400         | Error: Bad Request        |
| 10  | POST   | `/products/P107`              | 400         | Error: Bad Request        |
| 11  | PUT    | `/products/P103` (full body)  | 200         | Successful Response       |
| 12  | PUT    | `/products/P103` (price only) | 400         | Error: Bad Request        |
| 13  | PATCH  | `/products/P101`              | 200         | Successful Response       |
| 14  | DELETE | `/products/P106`              | 200         | Successful Response       |
| 15  | DELETE | `/products/P106` (again)      | 404         | Error: Not Found          |

1. In request 2, is `category=fashion` a path parameter or a query parameter? How can you tell?
	Ans:- It is a query parameter because it takes "input" category "fashion" from user.
	
2. Requests 8 and 9 send exactly the same thing. Why are the status codes different?
	Ans:- Because we have already added the product P106 with all it's categories so we cannot add another product with same product ID P106 and it's same other categories. That's why in request 9 we get status code 400.
	
3. Requests 12 and 13 both send only a price. Why does one fail and the other work?
	Ans:- Because in request 12 we use PUT which requires all the other parameters such as "name", "category" and "stock" whereas request 13 uses PATCH through which we can update price of an existing product.
	
4. Request 7 gives 422 and request 10 gives 400. Both are client mistakes. What's the difference between them?
	Ans:- Request 7 gives 422 because the input is given is string for quantity which is not supported as the input should be integer. Request 10 gives 400 because we are only giving half of the inputs since we should be also giving "category" and "stock". Both are different because one is basically an invalid input and the other one does not give full information.
	
5. What changed when you ran request 1 again after request 13?
	Ans:- Price of Smartphone X1 updated to 13999.

## Part 2: Inside a request and a response

1. In the **Curl** box of a POST request, write down the method, the URL, one header and the body.
	Ans:- curl -X 'POST' \
		  'http://127.0.0.1:8000/products/P108' \
		  -H 'accept: */*' \
		  -H 'Content-Type: application/json' \
		  -d '{"name": "Gel Pen", "category": "Stationery", "price": 49, "stock": 100}'
		  
2. What is the first line of the `curl -i` output? What are its three parts?
	Ans:- HTTP/1.1 200 OK. Three parts: HTTP/1.1 = Protocol, 200 = Status code, OK = Response
	
3. What is the `content-type` of the response? What does it tell the client?
	Ans:- application/json. It tells the client that it's a json file.
	
4. What status code did `DELETE /products` give, and why?
	Ans:- 405. In my opinion it's because we didn't mention any specific product to delete.
	
5. Copy one line from the server's log and point out the method, the path and the status code.
	Ans:- "PUT /products/P103 HTTP/1.1" 200 OK. Method = PUT, Path = /products/P103 HTTP/1.1 and Status Code = 200
	
6. In the browser's Network tab, what is the **Request Method** and **Status Code** of `/products/P103`?
	Ans:- Not showing method instead it's showing Type = fetch and Status Code = 200.
	
7. `/products/P999` and `/productz` are both 404. Who wrote each message, and why are they different?
	Ans:- /products/P999 is 404 because that product doesn't exists and it is given in the front end. /productz is 404 because it is not initialized and it is given in the backend.

## Part 3: Exploring FastAPI

1. What does `--reload` do?
	Ans:- It reloads the server whenever we make any changes in the code.
	
2. What is the difference between `/docs` and `/redoc`?
	Ans:- /docs is an automatic interative API documentation by Swagger UI.
		/redocs is an alternative interactive documentation by Redocs.
		
3. What is `/openapi.json`, and how is it related to `/docs`?
	Ans:- /openapi.json is the backend of /docs which is the frontend.
	
4. How does FastAPI decide whether a function parameter is a path parameter or a query parameter?
	Ans:- When function parameters are declared which are not part of path parameters FastAPI decides it as query parameters.
	
5. What happens if a query parameter has no default value and the URL doesn't include it? (Try `/search` with no `q` after you build Task 2.)
	Ans:- 
6. Write one thing you found in the FastAPI documentation that we didn't cover in class.
