from playwright.sync_api import Playwright, expect, sync_playwright

from utils.JsonDataHandling import json_data_from_file

def test_getapi(playwright: Playwright):
    context = playwright.request.new_context()
    #response = context.get("https://dummyjson.com/product")
    response = context.get("https://dummyjson.com/product",headers={"Content-Type": "application/json","authorization":"Bearer 123456789"})
    assert response.status == 200
    expect(response).to_be_ok()
    resBody=response.json()
    responseBodyProducts=resBody['products']
    assert responseBodyProducts[0]['title'] == 'Essence Mascara Lash Princess1'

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
