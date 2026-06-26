import requests

class Post_Api:
    URL_BASE = "https://jsonplaceholder.typicode.com/"

    def get_post(self, post_id):
        return requests.get(
            f"{self.URL_BASE}/users/{post_id}"
        )
    
    def create_post(self, title, body, user_id):

        data = {
            "title": title,
            "body": body,
            "user_id": user_id
        }

        return requests.post(
            f"{self.URL_BASE}/posts",
            json=data
        )
    
    def delete_post(self, post_id):
        response = requests.delete(f"{self.URL_BASE}/users/{post_id}")
        if response.status_code == 204:
            print("Post eliminado")
        else:
            print(f"Error: {response.status_code}")
        return response