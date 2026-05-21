import json

def test_api_get(playwright):
    request = playwright.request.new_context(
        extra_http_headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "x-api-key": "free_user_3D7mSD9Yv4Ia7es4g7TLjgTjuDb"
        }
    )
    # response = request.get("https://jsonplaceholder.typicode.com/posts/1")
    response = request.get("https://reqres.in/api/users?page=2")
    assert response.status == 200
    json_data = response.json()
    print("\n", json.dumps(json_data, indent=4))
    # assert json_data["id"] == 1
    request.dispose()

def test_orange_hrm__api(playwright):
    api_request = playwright.request
    api_context = api_request.new_context(
        base_url="https://opensource-demo.orangehrmlive.com",
        extra_http_headers={
            "Accept": "application/json",
            "Cookie": "orangehrm=l35gem8ud4o68uvd9g8ffk9of5"
        }
    )

    response = api_context.get("/web/index.php/api/v2/buzz/feed?limit=5&offset=0&sortOrder=DESC&sortField=share.createdAtUtc")
    print(json.dumps(response.json(), indent=4))

    response2 = api_context.get("/web/index.php/api/v2/dashboard/employees/locations")
    print(json.dumps(response2.json(), indent=4))