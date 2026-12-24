from playwright.sync_api import Playwright, expect, sync_playwright, Page


from utils.JsonDataHandling import json_data_from_file

def test_getapi(playwright: Playwright):
    context = playwright.request.new_context()
    #response = context.get("https://dummyjson.com/product")
    response = context.get("https://dummyjson.com/product",headers={"Content-Type": "application/json","authorization":"Bearer 123456789"})
    assert response.status == 200
    expect(response).to_be_ok()
    resBody=response.json()
    responseBodyProducts=resBody['products']
    assert responseBodyProducts[0]['title'] == 'Essence Mascara Lash Princess'

def test_getapi2(playwright: Playwright):
    context = playwright.request.new_context(extra_http_headers={"username": "test123","password": "test123"})
    response = context.get("https://dummyjson.com/product")   
    assert response.status == 200  
    resBody=response.json()
    responseBodyProducts=resBody['products']
    assert responseBodyProducts[0]['title'] == 'Essence Mascara Lash Princess'  

def test_postapi(playwright: Playwright):
    context = playwright.request.new_context(extra_http_headers={"username": "test123","password": "test123"})
    body=json_data_from_file("data//create_products.json")
    response = context.post("https://dummyjson.com/products/add", data=body)   
    assert response.status == 201 

def test_apiMocking(page: Page):

    def mock_api(route):
        route.fulfill(
            status=200,
            content_type="application/json",
            json={
                "product": "101",
                "title": "Essence Mascara Lash Princess",
                "price": "$10"
            },
            headers={
                "Access-Control-Allow-Origin": "*"
            }
        )

    page.goto("https://dummyjson.com")

    page.route("https://dummyjson.com/products", mock_api)

    response = page.evaluate("""
        async () => {
            const response = await fetch(
                "https://dummyjson.com/products"
            );
            return await response.json();
        }
    """)

    print(response)

    assert response["product"] == "101"
    assert response["price"] == "$10"