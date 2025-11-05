from locust import HttpUser, task, between

class MyUser(HttpUser):
    wait_time = between(1, 3)  # seconds between tasks

    @task
    def test_post_api(self):
        payload = {"name": "Saad", "age": 25, "city": "Karachi", "salary": 55000}
        self.client.post("/predict", json=payload)
